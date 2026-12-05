#!/usr/bin/env python3
"""
Heart Universe Wiki — Cognitive OS v2.1 Tri-State Fact Correction Sweep (fact_sweep.py)
Zero third-party dependencies (Python 3.10+ standard library only).

Implements Write-Correctness Laws inspired by Google Cloud Knowledge Compiler (vault-correct):
  1. Plan-by-Default: read-only dry-run unless --apply is explicitly passed.
  2. Explicit --stale required (no fuzzy or heuristic guesswork).
  3. Tri-State Classification:
     - AUTHORITATIVE : canonical target node updated in place with --new
     - RESTATEMENT   : active wiki pages refactored into [[authoritative-slug]] links (or --restatement-text)
     - HISTORICAL    : raw/, wiki/log.md, wiki/maintenance/, wiki/summaries/, dated files, deprecated/archived pages -> byte-immutable
  4. Hard Exclusions: GEMINI.md, AGENTS.md, CLAUDE.md, SKILL.md, index.md, hooks.json, plugin.json, .agents/, visuals/, dotfiles, symlinks.
  5. Syntax-Aware Masking: YAML frontmatter, fenced code blocks, inline code spans, and existing [[wikilinks]] are masked before matching.
  6. Pre-Read SHA-256 Atomic CAS: verifies pre-read digest right before temp + fsync + os.replace; exits with code 2 on concurrent mutation.

Exit Codes:
  0 = success (plan generated or edits applied cleanly)
  1 = validation / guardrail violation
  2 = IO / argument / SHA-256 CAS concurrency conflict
"""

from __future__ import annotations

import argparse
import difflib
import hashlib
import json
import os
import re
import sys
import tempfile
from dataclasses import dataclass
from datetime import datetime, timezone
from pathlib import Path

DEFAULT_PROJECT_ROOT = Path(__file__).resolve().parents[4]

EXCLUDED_BASENAMES = {
    "GEMINI.md",
    "AGENTS.md",
    "CLAUDE.md",
    "SKILL.md",
    "purpose.md",
    "hooks.json",
    "plugin.json",
    "index.md",
}

EXCLUDED_TOP_DIRS = {
    ".agents",
    ".git",
    "visuals",
    "skills",
    "rules",
}

HISTORICAL_STATUSES = {
    "deprecated",
    "superseded",
    "archived",
    "completed",
    "done",
}

DATED_NAME_RE = re.compile(r"(?:\d{4}-\d{2}-\d{2}|\(\d{4}-\d{2}\))")
ESCAPED_PIPE_WIKILINK_RE = re.compile(r"\[\[[^\]]*\\\|[^\]]*\]\]")

# Mask patterns applied in strict priority order on the full text
FRONTMATTER_RE = re.compile(r"\A---\r?\n.*?\r?\n---(?:\r?\n|\Z)", re.DOTALL)
FENCE_RE = re.compile(r"(^|\n)(```|~~~)[^\n]*\n.*?\n\2[ \t]*(?=\n|\Z)", re.DOTALL)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")
WIKILINK_RE = re.compile(r"\[\[[^\]\n]+\]\]")


@dataclass
class SweepItem:
    rel_path: str
    classification: str  # AUTHORITATIVE | RESTATEMENT | HISTORICAL | EXCLUDED
    reason: str
    match_count: int
    sha256: str
    original_text: str = ""
    updated_text: str = ""
    diff: str = ""


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def parse_frontmatter(text: str) -> dict[str, str]:
    lines = (text or "").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields: dict[str, str] = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line and not line.startswith((" ", "\t", "-")):
            k, _, v = line.partition(":")
            fields[k.strip().lower()] = v.strip().strip("\"'")
    return fields


def is_excluded(path: Path, root: Path) -> tuple[bool, str]:
    if path.is_symlink():
        return True, "symlink_excluded"
    try:
        resolved = path.resolve(strict=False)
        root_resolved = root.resolve(strict=False)
        rel = resolved.relative_to(root_resolved)
    except ValueError:
        return True, "outside_workspace_root"

    parts = rel.parts
    if not parts:
        return True, "workspace_root"
    if any(p.startswith(".") for p in parts):
        return True, "dot_path_excluded"
    if parts[0] in EXCLUDED_TOP_DIRS:
        return True, f"excluded_dir:{parts[0]}"
    if path.name in EXCLUDED_BASENAMES:
        return True, f"excluded_reserved_file:{path.name}"
    return False, ""


def is_historical(rel: Path, fm: dict[str, str]) -> tuple[bool, str]:
    parts = rel.parts
    if not parts:
        return True, "empty_path"
    if parts[0] in {"raw", "archive", "meetings", "journal", "incidents"}:
        return True, f"historical_dir:{parts[0]}"
    if parts[0] == "wiki":
        if len(parts) == 2 and parts[1] == "log.md":
            return True, "historical_log"
        if len(parts) >= 2 and parts[1] in {"maintenance", "summaries", "sources"}:
            return True, f"historical_wiki_dir:wiki/{parts[1]}"
    if DATED_NAME_RE.search(rel.name):
        return True, "dated_snapshot_filename"
    status = fm.get("status", "").lower()
    if status in HISTORICAL_STATUSES:
        return True, f"historical_status:{status}"
    return False, ""


def compute_masked_ranges(text: str) -> list[tuple[int, int]]:
    """Return sorted, merged [start, end) character ranges that must never be edited."""
    ranges: list[tuple[int, int]] = []

    m_fm = FRONTMATTER_RE.match(text)
    if m_fm:
        ranges.append((m_fm.start(), m_fm.end()))

    for pattern in (FENCE_RE, INLINE_CODE_RE, WIKILINK_RE):
        for m in pattern.finditer(text):
            ranges.append((m.start(), m.end()))

    if not ranges:
        return []
    ranges.sort()
    merged: list[tuple[int, int]] = [ranges[0]]
    for s, e in ranges[1:]:
        ps, pe = merged[-1]
        if s <= pe:
            merged[-1] = (ps, max(pe, e))
        else:
            merged.append((s, e))
    return merged


def replace_unmasked(text: str, stale: str, replacement: str) -> tuple[str, int]:
    """Replace exact occurrences of `stale` strictly outside masked syntax zones."""
    if not stale:
        return text, 0
    masked = compute_masked_ranges(text)
    out: list[str] = []
    pos = 0
    count = 0
    n = len(text)

    # Walk unmasked segments between masked ranges
    unmasked_segments: list[tuple[int, int]] = []
    cursor = 0
    for ms, me in masked:
        if cursor < ms:
            unmasked_segments.append((cursor, ms))
        cursor = max(cursor, me)
    if cursor < n:
        unmasked_segments.append((cursor, n))

    last_written = 0
    for seg_s, seg_e in unmasked_segments:
        if seg_s > last_written:
            out.append(text[last_written:seg_s])
        segment = text[seg_s:seg_e]
        hits = segment.count(stale)
        if hits:
            count += hits
            out.append(segment.replace(stale, replacement))
        else:
            out.append(segment)
        last_written = seg_e

    if last_written < n:
        out.append(text[last_written:])

    return "".join(out), count


def stamp_updated_at(text: str, today_str: str) -> str:
    """Insert or refresh `updated_at: YYYY-MM-DD` in YAML frontmatter (authoritative file only)."""
    m_fm = FRONTMATTER_RE.match(text)
    if not m_fm:
        return text
    fm_block = text[: m_fm.end()]
    rest = text[m_fm.end() :]
    lines = fm_block.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return text

    # Find closing '---'
    close_idx = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            close_idx = i
            break
    if close_idx is None:
        return text

    newline = "\r\n" if lines[0].endswith("\r\n") else "\n"
    for i in range(1, close_idx):
        if re.match(r"^updated_at\s*:", lines[i]):
            lines[i] = f'updated_at: "{today_str}"{newline}'
            return "".join(lines) + rest

    lines.insert(close_idx, f'updated_at: "{today_str}"{newline}')
    return "".join(lines) + rest


def resolve_authoritative_path(root: Path, authoritative: str | None) -> tuple[Path | None, str]:
    """Resolve an authoritative slug or relative path within the workspace."""
    if not authoritative:
        return None, ""
    raw_ref = authoritative.strip()
    candidate = root / raw_ref
    if candidate.is_file():
        return candidate, candidate.stem

    # Bare slug lookup under wiki/concepts/ and wiki/entities/ (then wiki/syntheses/)
    slug = Path(raw_ref).stem if raw_ref.endswith(".md") else raw_ref
    wiki_dir = root / "wiki"
    matches: list[Path] = []
    if wiki_dir.is_dir():
        for p in sorted(wiki_dir.rglob("*.md")):
            if "maintenance" in p.relative_to(wiki_dir).parts:
                continue
            if p.stem.lower() == slug.lower():
                matches.append(p)
    if len(matches) == 1:
        return matches[0], matches[0].stem
    if len(matches) > 1:
        raise ValueError(f"Ambiguous authoritative slug '{authoritative}': {[str(m.relative_to(root)) for m in matches]}")
    raise FileNotFoundError(f"Authoritative target not found: '{authoritative}'")


def build_plan(
    root: Path,
    stale: str,
    new_value: str | None = None,
    authoritative: str | None = None,
    restatement_mode: str = "link",
    restatement_text: str | None = None,
    stamp_updated: bool = False,
    today_str: str | None = None,
) -> tuple[list[SweepItem], str | None]:
    """Scan workspace and build a tri-state correction plan without modifying any files."""
    if not stale:
        raise ValueError("--stale must be a non-empty string")
    if today_str is None:
        today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    auth_path, auth_slug = resolve_authoritative_path(root, authoritative)

    # Validate authoritative target against guardrails
    if auth_path is not None:
        excl, excl_reason = is_excluded(auth_path, root)
        if excl:
            raise PermissionError(f"Authoritative target is hard-excluded ({excl_reason}): {auth_path.relative_to(root)}")
        auth_rel = auth_path.relative_to(root)
        auth_text = auth_path.read_text(encoding="utf-8", errors="replace")
        hist, hist_reason = is_historical(auth_rel, parse_frontmatter(auth_text))
        if hist:
            raise PermissionError(f"Authoritative target is immutable HISTORICAL ({hist_reason}): {auth_rel}")

    if restatement_mode == "link":
        if restatement_text is not None:
            restate_repl = restatement_text
        elif auth_slug:
            restate_repl = f"[[{auth_slug}]]"
        else:
            raise ValueError("--authoritative or --restatement-text is required when --restatement-mode=link")
    elif restatement_mode == "replace":
        if restatement_text is not None:
            restate_repl = restatement_text
        elif new_value is not None:
            restate_repl = new_value
        else:
            raise ValueError("--new or --restatement-text is required when --restatement-mode=replace")
    else:
        raise ValueError(f"Unsupported restatement_mode: {restatement_mode}")

    # Guard table-pipe invariant: never emit escaped pipe inside [[Target\|Alias]]
    for val in (new_value or "", restate_repl):
        if ESCAPED_PIPE_WIKILINK_RE.search(val):
            raise ValueError(f"Escaped pipe '\\|' inside wikilink is forbidden (use [[Target|Alias]]): {val}")

    auth_resolved = auth_path.resolve() if auth_path is not None else None
    items: list[SweepItem] = []

    # Scan markdown files across wiki/ and raw/ (plus root md files so excluded/historical visibility is explicit)
    scan_candidates: list[Path] = []
    for top in (root / "wiki", root / "raw"):
        if top.is_dir():
            scan_candidates.extend(sorted(top.rglob("*.md")))
    for p in sorted(root.glob("*.md")):
        scan_candidates.append(p)

    seen_paths: set[Path] = set()
    for path in scan_candidates:
        if path in seen_paths:
            continue
        seen_paths.add(path)

        excl, excl_reason = is_excluded(path, root)
        if excl:
            # Record excluded file only if it would otherwise match --stale (for transparency)
            if not path.is_symlink() and path.is_file():
                try:
                    raw_b = path.read_bytes()
                    txt = raw_b.decode("utf-8", errors="replace")
                    _, cnt = replace_unmasked(txt, stale, stale)
                    if cnt > 0:
                        items.append(SweepItem(
                            rel_path=str(path.relative_to(root)),
                            classification="EXCLUDED",
                            reason=excl_reason,
                            match_count=cnt,
                            sha256=sha256_bytes(raw_b),
                        ))
                except OSError:
                    pass
            continue

        rel = path.relative_to(root)
        raw_bytes = path.read_bytes()
        digest = sha256_bytes(raw_bytes)
        text = raw_bytes.decode("utf-8", errors="replace")
        fm = parse_frontmatter(text)

        hist, hist_reason = is_historical(rel, fm)
        if hist:
            _, cnt = replace_unmasked(text, stale, stale)
            if cnt > 0:
                items.append(SweepItem(
                    rel_path=str(rel),
                    classification="HISTORICAL",
                    reason=hist_reason,
                    match_count=cnt,
                    sha256=digest,
                ))
            continue

        is_auth = auth_resolved is not None and path.resolve() == auth_resolved
        if is_auth:
            if new_value is None:
                raise ValueError("--new is required when --authoritative matches a file")
            updated, cnt = replace_unmasked(text, stale, new_value)
            if cnt > 0:
                if stamp_updated:
                    updated = stamp_updated_at(updated, today_str)
                diff_str = "".join(difflib.unified_diff(
                    text.splitlines(keepends=True),
                    updated.splitlines(keepends=True),
                    fromfile=f"a/{rel}",
                    tofile=f"b/{rel}",
                ))
                items.append(SweepItem(
                    rel_path=str(rel),
                    classification="AUTHORITATIVE",
                    reason="canonical_target",
                    match_count=cnt,
                    sha256=digest,
                    original_text=text,
                    updated_text=updated,
                    diff=diff_str,
                ))
        else:
            updated, cnt = replace_unmasked(text, stale, restate_repl)
            if cnt > 0:
                diff_str = "".join(difflib.unified_diff(
                    text.splitlines(keepends=True),
                    updated.splitlines(keepends=True),
                    fromfile=f"a/{rel}",
                    tofile=f"b/{rel}",
                ))
                items.append(SweepItem(
                    rel_path=str(rel),
                    classification="RESTATEMENT",
                    reason=f"active_restatement:{restatement_mode}",
                    match_count=cnt,
                    sha256=digest,
                    original_text=text,
                    updated_text=updated,
                    diff=diff_str,
                ))

    return items, auth_slug or None


def atomic_cas_write(path: Path, expected_sha256: str, new_content: str) -> None:
    """Verify pre-read SHA-256 digest and atomically replace via temp + fsync + os.replace."""
    current_bytes = path.read_bytes()
    current_sha256 = sha256_bytes(current_bytes)
    if current_sha256 != expected_sha256:
        raise RuntimeError(
            f"CAS_CONFLICT: {path} changed concurrently "
            f"(expected {expected_sha256[:12]}, got {current_sha256[:12]})"
        )

    mode = path.stat().st_mode
    new_bytes = new_content.encode("utf-8")
    fd, tmp_name = tempfile.mkstemp(prefix=".fact_sweep_", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(new_bytes)
            f.flush()
            os.fsync(f.fileno())
        os.chmod(tmp_name, mode)
        os.replace(tmp_name, path)
    except Exception:
        try:
            os.unlink(tmp_name)
        except OSError:
            pass
        raise


def apply_plan(root: Path, items: list[SweepItem]) -> list[str]:
    """Apply AUTHORITATIVE and RESTATEMENT edits with strict pre-write SHA-256 CAS verification."""
    editable = [it for it in items if it.classification in {"AUTHORITATIVE", "RESTATEMENT"}]
    # Phase 1: pre-verify ALL digests before modifying ANY file (all-or-nothing pre-check)
    for it in editable:
        target = root / it.rel_path
        current_sha = sha256_bytes(target.read_bytes())
        if current_sha != it.sha256:
            raise RuntimeError(
                f"CAS_CONFLICT: {it.rel_path} modified between plan and apply "
                f"(expected {it.sha256[:12]}, got {current_sha[:12]})"
            )

    applied: list[str] = []
    # Phase 2: atomic temp + fsync + os.replace per file (re-verifying CAS right before swap)
    for it in editable:
        target = root / it.rel_path
        atomic_cas_write(target, it.sha256, it.updated_text)
        applied.append(it.rel_path)
    return applied


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Heart Universe Wiki Tri-State Fact Correction Sweep (Plan-by-Default + SHA-256 CAS)"
    )
    parser.add_argument("--stale", required=True, help="Exact stale string to locate (required)")
    parser.add_argument("--new", dest="new_value", help="Replacement text for AUTHORITATIVE target (or replace mode)")
    parser.add_argument("--authoritative", help="Canonical target slug or relative path (e.g., open-knowledge-format)")
    parser.add_argument(
        "--restatement-mode",
        choices=("link", "replace"),
        default="link",
        help="How to update active RESTATEMENT files (default: link -> [[authoritative-slug]])",
    )
    parser.add_argument("--restatement-text", help="Custom replacement string for RESTATEMENT files")
    parser.add_argument("--stamp-updated", action="store_true", help="Refresh updated_at in AUTHORITATIVE frontmatter")
    parser.add_argument("--root", type=Path, default=DEFAULT_PROJECT_ROOT, help="Workspace root directory")
    parser.add_argument("--apply", action="store_true", help="Apply planned edits atomically via SHA-256 CAS")
    parser.add_argument("--diff", action="store_true", help="Print unified diffs for planned edits")
    parser.add_argument("--json", action="store_true", help="Emit structured JSON output")
    args = parser.parse_args(argv)

    try:
        items, auth_slug = build_plan(
            root=args.root,
            stale=args.stale,
            new_value=args.new_value,
            authoritative=args.authoritative,
            restatement_mode=args.restatement_mode,
            restatement_text=args.restatement_text,
            stamp_updated=args.stamp_updated,
        )
    except (ValueError, PermissionError) as e:
        if args.json:
            print(json.dumps({"error": str(e), "exit_code": 1}, ensure_ascii=False, indent=2))
        else:
            print(f"VALIDATION_ERROR: {e}", file=sys.stderr)
        return 1
    except (FileNotFoundError, OSError) as e:
        if args.json:
            print(json.dumps({"error": str(e), "exit_code": 2}, ensure_ascii=False, indent=2))
        else:
            print(f"IO_ERROR: {e}", file=sys.stderr)
        return 2

    applied_files: list[str] = []
    if args.apply:
        try:
            applied_files = apply_plan(args.root, items)
        except RuntimeError as e:
            if args.json:
                print(json.dumps({"error": str(e), "exit_code": 2}, ensure_ascii=False, indent=2))
            else:
                print(f"{e}", file=sys.stderr)
            return 2
        except OSError as e:
            if args.json:
                print(json.dumps({"error": str(e), "exit_code": 2}, ensure_ascii=False, indent=2))
            else:
                print(f"IO_ERROR: {e}", file=sys.stderr)
            return 2

    summary = {
        "dry_run": not args.apply,
        "stale": args.stale,
        "authoritative_slug": auth_slug,
        "counts": {
            "AUTHORITATIVE": sum(1 for i in items if i.classification == "AUTHORITATIVE"),
            "RESTATEMENT": sum(1 for i in items if i.classification == "RESTATEMENT"),
            "HISTORICAL": sum(1 for i in items if i.classification == "HISTORICAL"),
            "EXCLUDED": sum(1 for i in items if i.classification == "EXCLUDED"),
        },
        "applied_files": applied_files,
        "items": [
            {
                "path": i.rel_path,
                "classification": i.classification,
                "reason": i.reason,
                "match_count": i.match_count,
                "sha256": i.sha256[:12],
                **({"diff": i.diff} if (args.diff and i.diff) else {}),
            }
            for i in items
        ],
    }

    if args.json:
        print(json.dumps(summary, ensure_ascii=False, indent=2))
    else:
        mode_tag = "APPLIED (SHA-256 CAS)" if args.apply else "DRY-RUN PLAN (0 writes; pass --apply to execute)"
        print(f"=== Heart Universe Tri-State Fact Sweep [{mode_tag}] ===")
        print(
            f"Counts: AUTHORITATIVE={summary['counts']['AUTHORITATIVE']} | "
            f"RESTATEMENT={summary['counts']['RESTATEMENT']} | "
            f"HISTORICAL={summary['counts']['HISTORICAL']} (preserved) | "
            f"EXCLUDED={summary['counts']['EXCLUDED']} (guarded)"
        )
        for it in items:
            print(f"  [{it.classification:13s}] {it.rel_path} (hits={it.match_count}, {it.reason}, sha={it.sha256[:10]})")
            if args.diff and it.diff:
                print(it.diff.rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
