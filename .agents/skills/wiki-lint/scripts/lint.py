#!/usr/bin/env python3
"""
Heart Universe Wiki — Cognitive OS v2.1 Immune Audit Engine (lint.py)
Zero third-party dependencies (standard library only; no PyYAML).
Combines 4 legacy checks + 9 Anthropic utilities.py::wiki_lint() checks + 10 Cognitive OS checks = 23 checks.
"""

import argparse
import hashlib
import os
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

PROJECT_ROOT = Path(os.environ.get("COGNITIVE_OS_VAULT", "")).resolve() if os.environ.get("COGNITIVE_OS_VAULT") else Path(__file__).resolve().parents[4]
WIKI_ROOT = PROJECT_ROOT / "wiki"
RAW_ROOT = PROJECT_ROOT / "raw"
GEMINI_PATH = PROJECT_ROOT / "GEMINI.md"
SCHEMA_LOCK_PATH = WIKI_ROOT / "maintenance" / "schema.lock"


def set_vault_root(vault_path: str | Path) -> None:
    global PROJECT_ROOT, WIKI_ROOT, RAW_ROOT, GEMINI_PATH, SCHEMA_LOCK_PATH
    PROJECT_ROOT = Path(vault_path).resolve()
    WIKI_ROOT = PROJECT_ROOT / "wiki"
    RAW_ROOT = PROJECT_ROOT / "raw"
    GEMINI_PATH = PROJECT_ROOT / "GEMINI.md"
    SCHEMA_LOCK_PATH = WIKI_ROOT / "maintenance" / "schema.lock"

ROOT_WHITELIST = {
    "index.md",
    "log.md",
    "hippocampus-buffer.md",
    "memory-hot.md",
    "escalations.md",
}

LEGAL_SUFFIXES = {
    "inc", "inc.", "llc", "l.l.c.", "lp", "l.p.",
    "ltd", "ltd.", "n.a.", "corp", "corp.", "co.",
}

WIKILINK_RE = re.compile(r"\[\[([^\]|\n#]+)(?:#[^\]|\n]+)?(?:\|[^\]\n]+)?\]\]")
CODE_FENCE_RE = re.compile(r"```.*?```", re.DOTALL)
CODE_SPAN_RE = re.compile(r"`[^`\n]*`")
SLUG_RULE_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
STUB_RE = re.compile(r"^\s*MOVED TO \[\[[^\]]+\]\]\s*$")
INCLUDE_RE = re.compile(r"@\[[^\]]*\]\(([^)]+)\)")

MD_REL_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)\s]+\.md)(?:#[^)\s]+)?\)")
CROSS_VAULT_NS_RE = re.compile(r"^(?:os|public|private):[a-z0-9-]+$", re.IGNORECASE)


def extract_link_targets(text: str) -> list[str]:
    """Extract local targets from bare [[slug]] wikilinks and RFC 3986 relative .md links."""
    targets = []
    for raw in WIKILINK_RE.findall(text):
        if CROSS_VAULT_NS_RE.match(raw.strip()):
            continue
        targets.append(raw)
    for rel in MD_REL_LINK_RE.findall(text):
        if rel.startswith(("http://", "https://", "file://")):
            continue
        stem = Path(rel).stem
        if stem:
            targets.append(stem)
    return targets

CONFLICT_RE = re.compile(r"\bCONFLICT\s*:")
VERIFIED_RE = re.compile(r"verified:\s*\d{4}-\d{2}-\d{2}")

CHECKS_META = {
    "missing_frontmatter": ("warn", "Legacy"),
    "dangling_links": ("error", "Legacy"),
    "orphans": ("warn", "Legacy"),
    "non_atomic_l2": ("warn", "Legacy"),
    "path_links": ("warn", "Anthropic"),
    "bad_slugs": ("warn", "Anthropic"),
    "name_mismatch": ("warn", "Anthropic"),
    "split_aliases": ("warn", "Anthropic"),
    "shared_aliases": ("error", "Anthropic"),
    "stubs": ("warn", "Anthropic"),
    "not_indexed": ("warn", "Anthropic"),
    "indexed_missing": ("error", "Anthropic"),
    "oversized": ("info", "Anthropic"),
    "borges_ratio": ("info", "CognitiveOS"),
    "injection_budget": ("error", "CognitiveOS"),
    "missing_origin": ("warn", "CognitiveOS"),
    "open_conflicts": ("info", "CognitiveOS"),
    "schema_drift": ("error", "CognitiveOS"),
    "root_whitelist": ("error", "CognitiveOS"),
    "hot_provenance": ("warn", "CognitiveOS"),
    "duplicate_stems": ("error", "CognitiveOS"),
    "verification_currency": ("warn", "CognitiveOS"),
    "stale_syntheses": ("info", "CognitiveOS"),
}


def strip_code(text: str) -> str:
    return CODE_SPAN_RE.sub("", CODE_FENCE_RE.sub("", text or ""))


def frontmatter_of(text: str) -> dict:
    """Zero-dependency frontmatter key: value reader (modeled on utilities.py::frontmatter_of)."""
    lines = (text or "").splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    fields = {}
    for line in lines[1:]:
        if line.strip() == "---":
            break
        if ":" in line and not line.startswith((" ", "\t", "-")):
            key, _, val = line.partition(":")
            fields[key.strip()] = val.strip()
    return fields


def alias_list(raw: str) -> list:
    """Quote-safe inline list splitter (modeled on utilities.py::alias_list)."""
    raw = (raw or "").strip()
    if not raw:
        return []
    if raw.startswith("[") and raw.endswith("]"):
        raw = raw[1:-1]
    items, current, quote = [], "", ""
    for ch in raw:
        if quote:
            if ch == quote:
                quote = ""
            else:
                current += ch
        elif ch in "\"'":
            quote = ch
        elif ch == ",":
            if current.strip():
                items.append(current.strip())
            current = ""
        else:
            current += ch
    if current.strip():
        items.append(current.strip())
    return items


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def parse_iso_timestamp(raw: str) -> datetime | None:
    """Parse strict YYYY-MM-DD or ISO-8601 timestamp into UTC-aware datetime; return None on failure (fail-closed)."""
    val = (raw or "").strip().strip("\"'")
    if not val:
        return None
    # Date-only: YYYY-MM-DD -> midnight UTC
    if re.fullmatch(r"\d{4}-\d{2}-\d{2}", val):
        try:
            return datetime.strptime(val, "%Y-%m-%d").replace(tzinfo=timezone.utc)
        except ValueError:
            return None
    # ISO-8601 datetime (support trailing Z)
    iso_val = val[:-1] + "+00:00" if val.endswith("Z") else val
    try:
        dt = datetime.fromisoformat(iso_val)
    except ValueError:
        return None
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    else:
        dt = dt.astimezone(timezone.utc)
    return dt


def collect_file_timestamps(wiki_files: list[Path]) -> dict[str, float]:
    """Return effective last-modified UNIX timestamps for wiki files using batched git history + dirty mtime."""
    ts_map: dict[str, float] = {}
    dirty_paths: set[str] = set()

    try:
        status_out = subprocess.check_output(
            ["git", "status", "--porcelain", "--", "wiki"],
            cwd=PROJECT_ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=10,
        )
        for line in status_out.splitlines():
            if len(line) >= 4:
                p_str = line[3:].strip().strip('"')
                if " -> " in p_str:
                    p_str = p_str.split(" -> ", 1)[1].strip().strip('"')
                dirty_paths.add(p_str)
    except Exception:
        pass

    try:
        log_out = subprocess.check_output(
            ["git", "log", "--name-only", "--format=COMMIT:%ct", "--", "wiki"],
            cwd=PROJECT_ROOT,
            text=True,
            stderr=subprocess.DEVNULL,
            timeout=15,
        )
        cur_ts: float | None = None
        for line in log_out.splitlines():
            if line.startswith("COMMIT:"):
                try:
                    cur_ts = float(line.split(":", 1)[1].strip())
                except ValueError:
                    cur_ts = None
            elif line.strip() and cur_ts is not None:
                rel = line.strip()
                if rel not in ts_map:
                    ts_map[rel] = cur_ts
    except Exception:
        pass

    for p in wiki_files:
        rel = str(p.relative_to(PROJECT_ROOT))
        if rel in dirty_paths or rel not in ts_map:
            try:
                ts_map[rel] = p.stat().st_mtime
            except OSError:
                pass
    return ts_map


def lock_schema() -> None:
    if not GEMINI_PATH.exists():
        print("ERROR: GEMINI.md not found.", file=sys.stderr)
        sys.exit(1)
    SCHEMA_LOCK_PATH.parent.mkdir(parents=True, exist_ok=True)
    digest = sha256_file(GEMINI_PATH)
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    SCHEMA_LOCK_PATH.write_text(f"{digest}  GEMINI.md\n# locked_at: {now}\n", encoding="utf-8")
    print(f"Schema lock updated: {SCHEMA_LOCK_PATH.relative_to(PROJECT_ROOT)} ({digest[:16]}...)")


def percentile(sorted_vals: list, p: float) -> float:
    if not sorted_vals:
        return 0.0
    k = (len(sorted_vals) - 1) * p
    f = int(k)
    c = min(f + 1, len(sorted_vals) - 1)
    if f == c:
        return sorted_vals[f]
    return sorted_vals[f] + (sorted_vals[c] - sorted_vals[f]) * (k - f)


def run_lint(deep: bool = False) -> dict:
    findings = {k: [] for k in CHECKS_META}
    metrics = {}

    wiki_files = sorted(WIKI_ROOT.rglob("*.md"))
    all_scan_files = list(wiki_files)
    if GEMINI_PATH.exists():
        all_scan_files.append(GEMINI_PATH)

    # Stem lookup (case-insensitive to match Obsidian & legacy lint)
    stem_to_paths = {}
    wiki_active_stems = {}
    for p in all_scan_files:
        stem_to_paths.setdefault(p.stem.lower(), []).append(p)
        if p != GEMINI_PATH and "maintenance" not in p.relative_to(WIKI_ROOT).parts:
            wiki_active_stems.setdefault(p.stem.lower(), []).append(p)

    # 0. duplicate_stems (ensures bare [[slug]] links are globally unambiguous)
    for stem_key, paths in sorted(wiki_active_stems.items()):
        if len(paths) > 1:
            findings["duplicate_stems"].append({
                "stem": stem_key,
                "paths": [str(p.relative_to(PROJECT_ROOT)) for p in sorted(paths)],
            })

    # 1. root_whitelist
    for child in sorted(WIKI_ROOT.iterdir()):
        if child.is_file() and child.name not in ROOT_WHITELIST:
            findings["root_whitelist"].append(str(child.relative_to(PROJECT_ROOT)))

    # 2. index.md targets
    index_path = WIKI_ROOT / "index.md"
    index_text = index_path.read_text(encoding="utf-8", errors="replace") if index_path.exists() else ""
    index_clean = strip_code(index_text)
    index_targets = set()
    for raw_t in extract_link_targets(index_clean):
        t = raw_t.strip()
        t_stem = Path(t).stem if ("/" in t or t.endswith(".md")) else t
        index_targets.add(t_stem.lower())

    # 3. escalations.md content (for open_conflicts cross-check)
    esc_path = WIKI_ROOT / "escalations.md"
    esc_text = esc_path.read_text(encoding="utf-8", errors="replace") if esc_path.exists() else ""

    # Track references for orphan detection, alias collisions, & synthesis drift
    referenced_stems = set()
    claimed_aliases = {}
    l2_ratios = []
    l2_stems = {}
    l3_links = []
    today_utc = datetime.now(timezone.utc).replace(hour=0, minute=0, second=0, microsecond=0)

    for fpath in all_scan_files:
        rel = str(fpath.relative_to(PROJECT_ROOT))
        is_gemini = fpath == GEMINI_PATH
        is_maintenance = (not is_gemini) and ("maintenance" in fpath.relative_to(WIKI_ROOT).parts)
        is_root_wiki = (not is_gemini) and (fpath.parent == WIKI_ROOT)
        text = fpath.read_text(encoding="utf-8", errors="replace")
        clean_text = strip_code(text)
        stem = fpath.stem

        # Stubs
        if not is_gemini and STUB_RE.match(text):
            findings["stubs"].append(rel)
            continue

        # Frontmatter & origin
        fm = frontmatter_of(text)
        if not is_gemini and not text.startswith("---"):
            findings["missing_frontmatter"].append(rel)
        if not is_gemini and not is_maintenance and not is_root_wiki:
            if not fm.get("origin"):
                findings["missing_origin"].append(rel)

        # bad_slugs
        if not is_gemini and not is_maintenance and not is_root_wiki:
            if not SLUG_RULE_RE.match(stem):
                findings["bad_slugs"].append(rel)

        # name_mismatch
        if not is_gemini and fm.get("name"):
            fm_name = fm["name"].strip("\"'")
            if fm_name != stem:
                findings["name_mismatch"].append({"path": rel, "name": fm_name, "stem": stem})

        # split_aliases & shared_aliases
        if not is_gemini and fm.get("aliases"):
            for alias in alias_list(fm.get("aliases", "")):
                if alias.lower() in LEGAL_SUFFIXES:
                    findings["split_aliases"].append({"path": rel, "alias": alias})
                else:
                    claimed_aliases.setdefault(alias.lower(), []).append(rel)

        # non_atomic_l2 (--deep)
        if deep and not is_gemini and fm.get("tier", "").strip("\"'") == "L2":
            if not re.search(r"## .*?(核心预测原子|Predictive Atoms)", text):
                findings["non_atomic_l2"].append(rel)

        # verification_currency (Check #22: monotonic verified_at >= updated_at/generated_at + fail-closed stale_after)
        if not is_gemini and not is_maintenance:
            ver_raw = fm.get("verified_at", "").strip("\"'")
            upd_raw = fm.get("updated_at", "").strip("\"'")
            gen_raw = fm.get("generated_at", "").strip("\"'")
            stale_raw = fm.get("stale_after", "").strip("\"'")

            ver_dt = parse_iso_timestamp(ver_raw) if ver_raw else None
            upd_dt = parse_iso_timestamp(upd_raw) if upd_raw else None
            gen_dt = parse_iso_timestamp(gen_raw) if gen_raw else None
            stale_dt = parse_iso_timestamp(stale_raw) if stale_raw else None

            if ver_raw and ver_dt is None:
                findings["verification_currency"].append({
                    "path": rel, "reason": "unparseable_verified_at", "value": ver_raw
                })
            if upd_raw and upd_dt is None:
                findings["verification_currency"].append({
                    "path": rel, "reason": "unparseable_updated_at", "value": upd_raw
                })
            if gen_raw and gen_dt is None:
                findings["verification_currency"].append({
                    "path": rel, "reason": "unparseable_generated_at", "value": gen_raw
                })
            if ver_dt is not None:
                ref_dts = [d for d in (upd_dt, gen_dt) if d is not None]
                if ref_dts and ver_dt < max(ref_dts):
                    findings["verification_currency"].append({
                        "path": rel,
                        "reason": "verification_predates_update",
                        "verified_at": ver_raw,
                        "reference": upd_raw or gen_raw,
                    })
            if stale_raw:
                if stale_dt is None:
                    findings["verification_currency"].append({
                        "path": rel, "reason": "unparseable_stale_after_fail_closed", "value": stale_raw
                    })
                elif stale_dt < today_utc:
                    findings["verification_currency"].append({
                        "path": rel, "reason": "stale_after_expired", "stale_after": stale_raw
                    })

        # Track L2 summary & L3 synthesis metadata for Check #23 (stale_syntheses)
        if not is_gemini and not is_maintenance:
            rel_parts = fpath.relative_to(WIKI_ROOT).parts
            tier_val = fm.get("tier", "").strip("\"'")
            if tier_val == "L2" or (rel_parts and rel_parts[0] == "summaries"):
                l2_stems[stem.lower()] = rel
            if tier_val == "L3" or (rel_parts and rel_parts[0] == "syntheses"):
                file_targets = set()
                for raw_t in extract_link_targets(clean_text):
                    t = raw_t.strip()
                    t_stem = Path(t).stem if ("/" in t or t.endswith(".md")) else t
                    file_targets.add(t_stem.lower())
                l3_links.append((rel, file_targets))

        # Wikilinks: dangling_links, path_links, referenced_stems
        for raw_t in extract_link_targets(clean_text):
            t = raw_t.strip()
            has_path = "/" in t or t.endswith(".md")
            t_stem = Path(t).stem if has_path else t
            t_key = t_stem.lower()
            referenced_stems.add(t_key)
            if t_key not in stem_to_paths:
                findings["dangling_links"].append({"path": rel, "target": t})
            elif has_path:
                findings["path_links"].append({"path": rel, "target": t})

        # not_indexed (scoped to syntheses/, concepts/, entities/)
        if not is_gemini:
            parts = fpath.relative_to(WIKI_ROOT).parts
            if parts and parts[0] in {"syntheses", "concepts", "entities"}:
                if stem.lower() not in index_targets:
                    findings["not_indexed"].append(rel)

        # oversized (>20 KB info, >100 KB warn, >8000 chars without Current picture)
        if not is_gemini and not is_maintenance:
            byte_size = len(text.encode("utf-8"))
            char_len = len(text)
            missing_cp = (
                char_len > 8000
                and not is_root_wiki
                and "## Current picture" not in text
            )
            if byte_size > 20_000 or missing_cp:
                findings["oversized"].append({
                    "path": rel,
                    "bytes": byte_size,
                    "chars": char_len,
                    "over_100kb": byte_size > 100_000,
                    "missing_current_picture": missing_cp,
                })

        # open_conflicts (skip maintenance & escalations itself)
        if not is_gemini and not is_maintenance and fpath != esc_path:
            for lineno, line in enumerate(clean_text.splitlines(), 1):
                if CONFLICT_RE.search(line):
                    registered = (stem in esc_text) or (rel in esc_text)
                    findings["open_conflicts"].append({
                        "path": rel,
                        "line": lineno,
                        "registered_in_escalations": registered,
                        "snippet": line.strip()[:120],
                    })

        # L2 Borges auxiliary ratio (only when raw >= 4 KB)
        if not is_gemini and fm.get("tier", "").strip("\"'") == "L2":
            origin_val = fm.get("origin", "").strip("\"'")
            if "|" in origin_val:
                raw_rel = origin_val.split("|", 1)[1].strip()
                raw_candidate = PROJECT_ROOT / raw_rel
                if raw_candidate.suffix.lower() == ".pdf":
                    sidecar = raw_candidate.with_suffix(".md")
                    if sidecar.exists():
                        raw_candidate = sidecar
                if raw_candidate.is_file():
                    raw_size = raw_candidate.stat().st_size
                    if raw_size >= 4096:
                        l2_size = len(text.encode("utf-8"))
                        l2_ratios.append((round(l2_size / raw_size, 3), rel, l2_size, raw_size))

    # shared_aliases
    for alias, paths in sorted(claimed_aliases.items()):
        uniq = sorted(set(paths))
        if len(uniq) > 1:
            findings["shared_aliases"].append({"alias": alias, "paths": uniq})

    # indexed_missing
    for t_key in sorted(index_targets):
        if t_key and t_key not in stem_to_paths:
            findings["indexed_missing"].append(t_key)

    # orphans (exclude index, gemini, maintenance/)
    for fpath in wiki_files:
        if "maintenance" in fpath.relative_to(WIKI_ROOT).parts:
            continue
        stem_key = fpath.stem.lower()
        if stem_key in {"index", "gemini"}:
            continue
        if stem_key not in referenced_stems:
            findings["orphans"].append(str(fpath.relative_to(PROJECT_ROOT)))

    # oversized sort
    findings["oversized"].sort(key=lambda x: -x["bytes"])

    # borges_ratio (global wiki md bytes / raw text bytes, PDF -> sidecar md)
    wiki_md_bytes = sum(
        p.stat().st_size for p in wiki_files
        if "maintenance" not in p.relative_to(WIKI_ROOT).parts
    )
    raw_text_bytes = 0
    if RAW_ROOT.exists():
        for rp in RAW_ROOT.rglob("*"):
            if rp.is_file() and rp.suffix.lower() in {".md", ".txt"}:
                raw_text_bytes += rp.stat().st_size
    global_ratio = round(wiki_md_bytes / raw_text_bytes, 3) if raw_text_bytes else 0.0
    sorted_l2 = sorted(r[0] for r in l2_ratios)
    metrics["borges_ratio"] = {
        "wiki_md_bytes": wiki_md_bytes,
        "raw_text_bytes": raw_text_bytes,
        "global_ratio": global_ratio,
        "l2_sample_count": len(sorted_l2),
        "l2_p50": round(percentile(sorted_l2, 0.50), 3),
        "l2_p90": round(percentile(sorted_l2, 0.90), 3),
        "l2_max": sorted_l2[-1] if sorted_l2 else 0.0,
    }
    findings["borges_ratio"].append(metrics["borges_ratio"])

    # injection_budget (expanded GEMINI.md + @includes)
    if GEMINI_PATH.exists():
        g_text = GEMINI_PATH.read_text(encoding="utf-8", errors="replace")
        g_bytes = len(g_text.encode("utf-8"))
        g_lines = len(g_text.splitlines())
        expanded_bytes = g_bytes
        included_files = []
        for inc in INCLUDE_RE.findall(g_text):
            inc_path = Path(inc) if Path(inc).is_absolute() else (PROJECT_ROOT / inc)
            if inc_path.is_file():
                ib = inc_path.stat().st_size
                expanded_bytes += ib
                included_files.append({"path": inc, "bytes": ib})
            else:
                findings["injection_budget"].append(f"ERROR: @include target missing: {inc}")

        metrics["injection_budget"] = {
            "gemini_lines": g_lines,
            "gemini_bytes": g_bytes,
            "expanded_bytes": expanded_bytes,
            "included_files": included_files,
        }
        if expanded_bytes > 24_000:
            findings["injection_budget"].append(
                f"ERROR: expanded GEMINI.md ({expanded_bytes} B) exceeds Antigravity 24,000 B cap"
            )
        elif expanded_bytes > 16_384:
            findings["injection_budget"].append(
                f"WARN: expanded GEMINI.md ({expanded_bytes} B) exceeds 16,384 B target"
            )
        if g_bytes > 10_240:
            findings["injection_budget"].append(
                f"WARN: GEMINI.md ({g_bytes} B) exceeds 10,240 B target"
            )

    hot_path = WIKI_ROOT / "memory-hot.md"
    if hot_path.exists():
        h_text = hot_path.read_text(encoding="utf-8", errors="replace")
        h_bytes = len(h_text.encode("utf-8"))
        h_lines = len(h_text.splitlines())
        metrics["memory_hot"] = {"lines": h_lines, "bytes": h_bytes}
        if h_bytes > 6144 or h_lines > 80:
            findings["injection_budget"].append(
                f"WARN: wiki/memory-hot.md ({h_lines} lines / {h_bytes} B) exceeds 80 lines / 6,144 B cap"
            )
        # hot_provenance: bullets under Active Focus / Verified Operating Rules must have [[link]] + verified: YYYY-MM-DD
        in_checked_section = False
        for lineno, line in enumerate(h_text.splitlines(), 1):
            stripped = line.strip()
            if stripped.startswith("## "):
                in_checked_section = any(k in stripped for k in ("Active Focus", "Verified Operating Rules"))
            elif in_checked_section and stripped.startswith("- "):
                has_link = bool(WIKILINK_RE.search(stripped) or MD_REL_LINK_RE.search(stripped))
                has_ver = bool(VERIFIED_RE.search(stripped))
                if not (has_link and has_ver):
                    findings["hot_provenance"].append({
                        "line": lineno,
                        "text": stripped[:100],
                        "missing": [m for m, ok in (("[[link]]", has_link), ("verified: YYYY-MM-DD", has_ver)) if not ok],
                    })

    # stale_syntheses (Check #23: flag L3 syntheses whose cited L2 summaries changed strictly later)
    file_ts = collect_file_timestamps(wiki_files)
    for synth_rel, targets in l3_links:
        synth_ts = file_ts.get(synth_rel)
        if synth_ts is None:
            continue
        newer_l2s = []
        for t_key in sorted(targets):
            l2_rel = l2_stems.get(t_key)
            if not l2_rel:
                continue
            l2_ts = file_ts.get(l2_rel)
            if l2_ts is not None and (l2_ts - synth_ts) > 60:
                newer_l2s.append({
                    "summary": l2_rel,
                    "summary_date": datetime.fromtimestamp(l2_ts, tz=timezone.utc).strftime("%Y-%m-%d"),
                })
        if newer_l2s:
            findings["stale_syntheses"].append({
                "synthesis": synth_rel,
                "synthesis_date": datetime.fromtimestamp(synth_ts, tz=timezone.utc).strftime("%Y-%m-%d"),
                "newer_summaries": newer_l2s,
            })

    # schema_drift
    if GEMINI_PATH.exists():
        current_hash = sha256_file(GEMINI_PATH)
        if not SCHEMA_LOCK_PATH.exists():
            findings["schema_drift"].append("LOCK_MISSING: run lint.py --lock-schema after carbon approval")
        else:
            locked_line = SCHEMA_LOCK_PATH.read_text(encoding="utf-8").splitlines()[0].strip()
            locked_hash = locked_line.split()[0] if locked_line else ""
            if locked_hash != current_hash:
                findings["schema_drift"].append(
                    f"DRIFT: GEMINI.md sha256 {current_hash[:12]} != locked {locked_hash[:12]}"
                )

    return {"findings": findings, "metrics": metrics, "deep": deep}


def format_markdown_report(result: dict) -> str:
    findings = result["findings"]
    metrics = result["metrics"]
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    lines = [
        "---",
        f'title: "Wiki Immune Audit Report ({datetime.now().strftime("%Y-%m-%d")})"',
        'type: "maintenance"',
        'origin: "lint | .agents/skills/wiki-lint/scripts/lint.py"',
        "---",
        "",
        f"# 🛡️ Cognitive OS v2.1 Immune Audit Report ({now})",
        "",
        f"## 📊 Summary ({len(CHECKS_META)} Checks)",
        "",
        "| Check | Group | Level | Count | Status |",
        "|---|---|---|---:|---|",
    ]
    for name, (level, group) in CHECKS_META.items():
        items = findings[name]
        cnt = len(items)
        if name == "borges_ratio":
            br = metrics["borges_ratio"]
            status = f"global={br['global_ratio']}x (p50={br['l2_p50']}x, p90={br['l2_p90']}x, n={br['l2_sample_count']})"
            cnt_str = "-"
        elif name == "non_atomic_l2" and not result["deep"]:
            status = "SKIP (use --deep)"
            cnt_str = "-"
        else:
            status = "PASS" if cnt == 0 else f"{level.upper()} ({cnt})"
            cnt_str = str(cnt)
        lines.append(f"| `{name}` | {group} | {level} | {cnt_str} | {status} |")

    if "injection_budget" in metrics:
        ib = metrics["injection_budget"]
        lines.extend([
            "",
            "## 📏 Injection & Borges Metrics",
            f"- `GEMINI.md`: **{ib['gemini_lines']} lines / {ib['gemini_bytes']} B** (expanded with includes: **{ib['expanded_bytes']} B** / 24,000 B Antigravity cap)",
        ])
    if "memory_hot" in metrics:
        mh = metrics["memory_hot"]
        lines.append(f"- `wiki/memory-hot.md`: **{mh['lines']} lines / {mh['bytes']} B** (cap: 80 lines / 6,144 B)")
    br = metrics["borges_ratio"]
    lines.append(
        f"- Global Borges Ratio: **{br['global_ratio']}x** (`wiki/` {br['wiki_md_bytes']:,} B ÷ `raw/` {br['raw_text_bytes']:,} B; L2 ≥4KB n={br['l2_sample_count']}, p50={br['l2_p50']}x, p90={br['l2_p90']}x, max={br['l2_max']}x)"
    )

    lines.append("\n## 🔍 Detailed Findings (Top 20 per check)\n")
    for name, (level, _) in CHECKS_META.items():
        if name == "borges_ratio":
            continue
        items = findings[name]
        if not items:
            continue
        lines.append(f"### `{name}` ({level.upper()}, {len(items)})")
        for it in items[:20]:
            lines.append(f"- {it}")
        if len(items) > 20:
            lines.append(f"- *... +{len(items) - 20} more*")
        lines.append("")
    return "\n".join(lines) + "\n"


def print_terminal_summary(result: dict) -> None:
    findings = result["findings"]
    metrics = result["metrics"]
    print(f"=== Heart Universe Wiki Immune Audit (deep={result['deep']}) ===")
    for name, (level, group) in CHECKS_META.items():
        items = findings[name]
        if name == "borges_ratio":
            br = metrics["borges_ratio"]
            print(f"[{group:11s}] {name:22s}: global={br['global_ratio']}x (wiki={br['wiki_md_bytes']:,}B / raw={br['raw_text_bytes']:,}B; L2 p50={br['l2_p50']}x p90={br['l2_p90']}x n={br['l2_sample_count']})")
            continue
        if name == "non_atomic_l2" and not result["deep"]:
            print(f"[{group:11s}] {name:22s}: SKIP (use --deep)")
            continue
        if not items:
            print(f"[{group:11s}] {name:22s}: PASS")
        else:
            sample = "; ".join(str(x) for x in items[:3])
            more = f" (+{len(items) - 3} more)" if len(items) > 3 else ""
            print(f"[{group:11s}] {name:22s}: {level.upper()} ({len(items)}) -> {sample}{more}")
    if "injection_budget" in metrics:
        ib = metrics["injection_budget"]
        print(f"Budget: GEMINI.md={ib['gemini_lines']}L/{ib['gemini_bytes']}B, expanded={ib['expanded_bytes']}B/24000B")


def main() -> None:
    parser = argparse.ArgumentParser(description="Heart Universe Wiki Immune Audit Engine")
    parser.add_argument("--deep", action="store_true", help="Enable legacy L2 Predictive Atoms check")
    parser.add_argument("--report", action="store_true", help="Write markdown report to wiki/maintenance/YYYY/MM/")
    parser.add_argument("--json", action="store_true", help="Print full JSON output")
    parser.add_argument("--strict", action="store_true", help="Exit non-zero if any error-level finding exists")
    parser.add_argument("--vault", type=str, default=None, help="Target external Cognitive OS vault root directory")
    parser.add_argument("--lock-schema", action="store_true", help="Update wiki/maintenance/schema.lock from GEMINI.md")
    args = parser.parse_args()
    if args.vault:
        set_vault_root(args.vault)

    if args.lock_schema:
        lock_schema()
        return

    result = run_lint(deep=args.deep)

    if args.report:
        today = datetime.now()
        out_dir = WIKI_ROOT / "maintenance" / today.strftime("%Y") / today.strftime("%m")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / f"lint-report-{today.strftime('%Y-%m-%d')}.md"
        out_path.write_text(format_markdown_report(result), encoding="utf-8")
        if not args.json:
            print(f"Report written: {out_path.relative_to(PROJECT_ROOT)}")

    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print_terminal_summary(result)

    if args.strict:
        has_error = False
        for name, (level, _) in CHECKS_META.items():
            if level == "error" and result["findings"][name]:
                # Ignore WARN-only messages inside injection_budget when checking --strict
                if name == "injection_budget":
                    if any(str(x).startswith("ERROR:") for x in result["findings"][name]):
                        has_error = True
                else:
                    has_error = True
        if has_error:
            sys.exit(1)


if __name__ == "__main__":
    main()
