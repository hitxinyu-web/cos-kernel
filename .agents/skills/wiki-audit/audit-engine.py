#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Ingest Auditor 4.0 — 碳硅共生高带宽审计与编译引擎
Compiles git diffs, rich YAML/excerpt/origin metadata, multi-tier synapse topology,
and lint.py immune telemetry into visuals/ingest-auditor/manifest.json,
then serves the zero-dependency Oklab visual auditor on 127.0.0.1:8420.
"""

import argparse
import http.server
import json
import os
import re
import socketserver
import subprocess
import sys
import time
import webbrowser
from threading import Thread

try:
    import yaml
except ImportError:
    yaml = None

DEFAULT_PORT = 8420
DEFAULT_HOST = "127.0.0.1"
BRAND_TITLE = "Heart Universe Cognitive OS — 碳硅双脑协同审计舱"
KERNEL_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
REPO_ROOT = os.path.abspath(os.environ.get("COGNITIVE_OS_VAULT", KERNEL_ROOT))
os.chdir(REPO_ROOT)

WIKILINK_RE = re.compile(r"\[\[([^\[\]\n]+)\]\]")
CODE_BLOCK_RE = re.compile(r"```[\s\S]*?```", re.MULTILINE)
INLINE_CODE_RE = re.compile(r"`[^`\n]+`")

MD_REL_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)\s]+\.md)(?:#[^)\s]+)?\)")


def extract_all_wikilink_slugs(text):
    out = []
    for raw in WIKILINK_RE.findall(text):
        slug = raw.split("|", 1)[0].split("#", 1)[0].strip()
        if ":" not in slug:
            out.append(slug)
    for rel in MD_REL_LINK_RE.findall(text):
        if not rel.startswith(("http://", "https://", "file://")):
            out.append(os.path.splitext(os.path.basename(rel))[0])
    return out



def run_cmd(args):
    try:
        res = subprocess.run(args, capture_output=True, text=True, check=True)
        return res.stdout.strip()
    except subprocess.CalledProcessError as e:
        print(f"❌ 运行命令出错 {args}: {e.stderr}", file=sys.stderr)
        return ""
    except FileNotFoundError:
        return ""


def parse_frontmatter(content):
    """Parse YAML frontmatter gracefully with or without PyYAML."""
    if not content.startswith("---"):
        return {}, content
    parts = content.split("---", 2)
    if len(parts) < 3:
        return {}, content
    yaml_text, body = parts[1], parts[2]
    fm = {}
    if yaml is not None:
        try:
            loaded = yaml.safe_load(yaml_text)
            if isinstance(loaded, dict):
                fm = loaded
                return fm, body
        except Exception:
            pass
    # Lightweight fallback parser
    cur_key = None
    for raw_line in yaml_text.splitlines():
        line = raw_line.rstrip()
        if not line.strip() or line.strip().startswith("#"):
            continue
        if re.match(r"^\s*-\s+", line) and cur_key:
            val = re.sub(r"^\s*-\s+", "", line).strip().strip('"').strip("'")
            fm.setdefault(cur_key, [])
            if isinstance(fm[cur_key], list):
                fm[cur_key].append(val)
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            k = k.strip()
            v = v.strip()
            if not v:
                cur_key = k
                fm[k] = []
            else:
                cur_key = None
                if v.startswith("[") and v.endswith("]"):
                    items = [x.strip().strip('"').strip("'") for x in v[1:-1].split(",") if x.strip()]
                    fm[k] = items
                else:
                    fm[k] = v.strip('"').strip("'")
    return fm, body


def extract_title_and_excerpt(content, fallback_label):
    fm, body = parse_frontmatter(content)
    title = str(fm.get("title") or "").strip()
    if not title:
        m = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
        if m:
            title = m.group(1).strip()
        else:
            title = fallback_label

    # Clean excerpt from first meaningful paragraph or callout body
    clean_lines = []
    in_code = False
    for line in body.splitlines():
        s = line.strip()
        if s.startswith("```"):
            in_code = not in_code
            continue
        if in_code or not s:
            if clean_lines and len(" ".join(clean_lines)) > 60:
                break
            continue
        if s.startswith("#") or s.startswith("---") or s.startswith("|"):
            continue
        # Strip blockquote & Obsidian callout headers
        if s.startswith(">"):
            s = re.sub(r"^>\s*", "", s)
            if re.match(r"^\[![A-Za-z]+\]", s):
                continue
        if not s:
            continue
        # Clean markdown decorators
        s = re.sub(r"\[\[([^\]|]+)\|([^\]]+)\]\]", r"\2", s)
        s = re.sub(r"\[\[([^\]]+)\]\]", r"\1", s)
        s = re.sub(r"\*\*([^*]+)\*\*", r"\1", s)
        s = re.sub(r"`([^`]+)`", r"\1", s)
        clean_lines.append(s)
        if len(" ".join(clean_lines)) >= 180:
            break

    excerpt = " ".join(clean_lines).strip()
    if len(excerpt) > 190:
        excerpt = excerpt[:187].rstrip() + "…"

    origin = str(fm.get("origin") or "").strip()
    origin_raw_path = ""
    if origin:
        m_raw = re.search(r"(raw/[^\s\"'|]+)", origin)
        if m_raw and os.path.exists(m_raw.group(1)):
            origin_raw_path = m_raw.group(1)

    return {
        "title": title,
        "excerpt": excerpt,
        "origin": origin,
        "originRawPath": origin_raw_path,
        "frontmatter": fm,
    }


def extract_wikilinks(content):
    """Extract unique bare kebab-case wikilink targets outside code spans/blocks."""
    _, body = parse_frontmatter(content)
    scrubbed = CODE_BLOCK_RE.sub("", body)
    scrubbed = INLINE_CODE_RE.sub("", scrubbed)
    targets = []
    seen = set()
    for raw in WIKILINK_RE.findall(scrubbed):
        target = raw.split("|", 1)[0].split("#", 1)[0].strip()
        if not target:
            continue
        if target.lower().endswith(".md"):
            target = target[:-3].strip()
        if "/" in target:
            target = target.rsplit("/", 1)[-1]
        norm = target.lower()
        if norm and norm not in seen:
            seen.add(norm)
            targets.append(norm)
    return targets


def classify_file(path):
    norm = path.replace("\\", "/")
    if norm.startswith("wiki/syntheses/"):
        dept = norm.split("/")[2] if len(norm.split("/")) > 3 else "general"
        return "synthesis", "L3", dept
    if norm.startswith("wiki/summaries/"):
        dept = norm.split("/")[2] if len(norm.split("/")) > 3 else "general"
        return "summary", "L2", dept
    if norm.startswith("wiki/concepts/"):
        dept = norm.split("/")[2] if len(norm.split("/")) > 3 else "general"
        return "concept", "L1", dept
    if norm.startswith("wiki/entities/"):
        dept = norm.split("/")[2] if len(norm.split("/")) > 3 else "general"
        return "entity", "L1", dept
    if norm == "GEMINI.md":
        return "meta", "Schema", "constitution"
    if norm.startswith(".agents/skills/"):
        return "meta", "Skill", "skills"
    return "meta", "System", "system"


def build_wiki_stem_index():
    """Index all wiki/*.md files by lowercase stem for contextual preview resolution."""
    index = {}
    for root, _, files in os.walk("wiki"):
        if "maintenance" in root.replace("\\", "/").split("/"):
            continue
        for fname in files:
            if not fname.endswith(".md"):
                continue
            stem = os.path.splitext(fname)[0].lower()
            full_path = os.path.join(root, fname).replace("\\", "/")
            ftype, tier, dept = classify_file(full_path)
            index[stem] = {
                "path": full_path,
                "type": ftype,
                "tier": tier,
                "department": dept,
            }
    if os.path.exists("GEMINI.md"):
        index["gemini"] = {
            "path": "GEMINI.md",
            "type": "meta",
            "tier": "Schema",
            "department": "constitution",
        }
    return index


def count_diff_stats(diff_text, file_path, op):
    if op == "added":
        try:
            with open(file_path, "r", encoding="utf-8", errors="replace") as f:
                return sum(1 for _ in f), 0
        except Exception:
            return 0, 0
    adds = 0
    dels = 0
    for line in (diff_text or "").splitlines():
        if line.startswith("+") and not line.startswith("+++"):
            adds += 1
        elif line.startswith("-") and not line.startswith("---"):
            dels += 1
    return adds, dels


def collect_lint_telemetry(changed_paths):
    """Run lint.py --json to embed immune health snapshot into manifest."""
    lint_script = ".agents/skills/wiki-lint/scripts/lint.py"
    telemetry = {
        "available": False,
        "schemaDrift": "UNKNOWN",
        "duplicateStems": 0,
        "openConflicts": 0,
        "injectionBudget": {"status": "UNKNOWN", "expandedBytes": 0, "capBytes": 24000, "targetBytes": 16384},
        "borgesRatio": {"globalRatio": 0.0, "l2P50": 0.0},
        "changedDanglingLinks": 0,
        "changedMissingOrigin": 0,
    }
    if not os.path.exists(lint_script):
        return telemetry

    try:
        res = subprocess.run(
            [sys.executable, lint_script, "--json"],
            capture_output=True,
            text=True,
            timeout=15,
        )
        if not res.stdout.strip():
            return telemetry
        data = json.loads(res.stdout)
        findings = data.get("findings", data) if isinstance(data.get("findings"), dict) else data
        metrics = data.get("metrics", {}) if isinstance(data.get("metrics"), dict) else {}
        changed_set = set(changed_paths)

        schema_findings = findings.get("schema_drift", [])
        if isinstance(schema_findings, list):
            telemetry["schemaDrift"] = "PASS" if len(schema_findings) == 0 else "DRIFT"
        elif isinstance(schema_findings, dict):
            telemetry["schemaDrift"] = schema_findings.get("status", "UNKNOWN")

        telemetry["duplicateStems"] = len(findings.get("duplicate_stems", []) or [])
        telemetry["openConflicts"] = len(findings.get("open_conflicts", []) or [])

        ib_metrics = metrics.get("injection_budget", {})
        ib_findings = findings.get("injection_budget", []) or []
        expanded_b = ib_metrics.get("expanded_bytes", 0)
        ib_status = "PASS"
        if expanded_b > 24000 or any("ERROR" in str(x).upper() for x in ib_findings):
            ib_status = "ERROR"
        elif expanded_b > 16384 or len(ib_findings) > 0:
            ib_status = "WARN"
        telemetry["injectionBudget"] = {
            "status": ib_status,
            "expandedBytes": expanded_b,
            "capBytes": 24000,
            "targetBytes": 16384,
        }

        br = metrics.get("borges_ratio", {})
        if isinstance(br, dict):
            telemetry["borgesRatio"] = {
                "globalRatio": br.get("global_ratio", 0.0),
                "l2P50": br.get("l2_p50", 0.0),
            }

        dangling = findings.get("dangling_links", []) or []
        telemetry["changedDanglingLinks"] = sum(
            1 for d in dangling if isinstance(d, dict) and d.get("path") in changed_set
        )

        missing_orig = findings.get("missing_origin", []) or []
        telemetry["changedMissingOrigin"] = sum(
            1 for p in missing_orig if p in changed_set
        )
        telemetry["available"] = True
    except Exception as e:
        print(f"⚠️ 获取 lint.py 免疫遥测失败（已降级跳过）: {e}", file=sys.stderr)

    return telemetry


class CustomAuditHandler(http.server.SimpleHTTPRequestHandler):
    def translate_path(self, path):
        local_path = super().translate_path(path)
        if not os.path.exists(local_path) and path.startswith("/visuals/ingest-auditor/"):
            rel = path.split("?", 1)[0].lstrip("/")
            kernel_candidate = os.path.join(KERNEL_ROOT, rel)
            if os.path.exists(kernel_candidate):
                return kernel_candidate
        return local_path

    def end_headers(self):
        self.send_header("Cache-Control", "no-store, no-cache, must-revalidate, max-age=0")
        self.send_header("Pragma", "no-cache")
        self.send_header("Expires", "0")
        super().end_headers()

    def log_message(self, format, *args):
        # Quiet normal static asset GETs; show errors and POSTs
        if args and str(args[0]).startswith("POST"):
            super().log_message(format, *args)

    def do_POST(self):
        if self.path == "/api/approve":
            try:
                content_length = int(self.headers.get("Content-Length", "0"))
                post_data = self.rfile.read(content_length)
                data = json.loads(post_data.decode("utf-8"))

                # Ensure backward compatibility while storing rich v4.0 structure
                decision = data.get("decision", "approved")
                global_fb = data.get("global_feedback", data.get("feedback", ""))
                file_reviews = data.get("file_reviews", [])

                payload = {
                    "version": "4.0",
                    "decision": decision,
                    "feedback": global_fb,
                    "global_feedback": global_fb,
                    "reviewed_count": data.get("reviewed_count", 0),
                    "total_count": data.get("total_count", 0),
                    "flagged_count": sum(1 for r in file_reviews if r.get("status") == "flagged"),
                    "file_reviews": file_reviews,
                    "batch_subtitle": data.get("batch_subtitle", ""),
                    "commit_range": data.get("commit_range", ""),
                    "timestamp": data.get("timestamp") or time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                }

                feedback_path = "wiki/maintenance/audit_feedback.json"
                os.makedirs(os.path.dirname(feedback_path), exist_ok=True)
                with open(feedback_path, "w", encoding="utf-8") as f:
                    json.dump(payload, f, indent=2, ensure_ascii=False)

                self.send_response(200)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.send_header("Access-Control-Allow-Origin", "*")
                self.end_headers()
                resp = {
                    "status": "success",
                    "decision": decision,
                    "path": feedback_path,
                    "message": "Structured carbon feedback captured.",
                }
                self.wfile.write(json.dumps(resp, ensure_ascii=False).encode("utf-8"))
                print(f"\n✨ [POST /api/approve] 碳基落锁 [{decision}] 已写入: {feedback_path} (已审 {payload['reviewed_count']}/{payload['total_count']}, 标红 {payload['flagged_count']})\n")
            except Exception as e:
                self.send_response(500)
                self.send_header("Content-Type", "application/json; charset=utf-8")
                self.end_headers()
                self.wfile.write(json.dumps({"status": "error", "message": str(e)}).encode("utf-8"))
                print(f"\n⚠️ [POST /api/approve] 处理反馈时出错: {e}\n", file=sys.stderr)
        else:
            self.send_error(501, "Unsupported method ('POST')")


def self_heal_file(path):
    """Run conservative self-healing ONLY on uncommitted dirty wiki/ markdown files."""
    if yaml is None:
        return
    try:
        with open(path, "r", encoding="utf-8") as f:
            content = f.read()

        modified = False
        frontmatter, body = parse_frontmatter(content)
        ftype, tier, dept = classify_file(path)

        inferred = False
        if not frontmatter.get("title"):
            m = re.search(r"^#\s+(.+)$", body, re.MULTILINE)
            frontmatter["title"] = m.group(1).strip() if m else os.path.splitext(os.path.basename(path))[0]
            inferred = True
        if not frontmatter.get("type"):
            frontmatter["type"] = ftype
            inferred = True
        if not frontmatter.get("tier"):
            frontmatter["tier"] = tier
            inferred = True
        if not frontmatter.get("origin") and ftype in ("summary", "synthesis", "concept", "entity"):
            frontmatter["origin"] = f"dream | {time.strftime('%Y-%m-%d')}"
            inferred = True

        if inferred or not content.startswith("---"):
            yaml_text = yaml.dump(frontmatter, allow_unicode=True, default_flow_style=False, sort_keys=False)
            content = f"---\n{yaml_text.strip()}\n---\n\n{body.lstrip()}"
            modified = True

        if modified:
            with open(path, "w", encoding="utf-8") as f:
                f.write(content)
            print(f"🔧 [Self-Healing] Synchronized frontmatter in {path}")
    except Exception as e:
        print(f"⚠️ [Self-Healing] Skipped {path}: {e}", file=sys.stderr)


def build_manifest(commits_window=None):
    print("==========================================================")
    print("⚡ Ingest Auditor 4.0 — 开启碳硅协同审计编译流程...")
    print(f"📂 根工作区: {REPO_ROOT}")
    print("==========================================================")

    def _extract_path(raw_part):
        cleaned = raw_part.strip().replace('"', "")
        if " -> " in cleaned:
            cleaned = cleaned.split(" -> ", 1)[1].strip().replace('"', "")
        return cleaned

    def _is_auditable(p):
        if "__pycache__" in p or p.startswith("wiki/maintenance/audit_feedback.json"):
            return False
        return p.startswith("wiki/") or p == "GEMINI.md" or p.startswith(".agents/skills/")

    status_output = run_cmd(["git", "status", "--short"])
    fallback_mode = False
    commit_range = "WORKING_TREE"
    wiki_lines = []

    if commits_window is None and status_output:
        for line in status_output.splitlines():
            if line.strip():
                parts = line.strip().split(None, 1)
                if len(parts) >= 2 and _is_auditable(_extract_path(parts[1])):
                    wiki_lines.append((parts[0], _extract_path(parts[1])))

    if not wiki_lines:
        fallback_mode = True
        windows_to_try = [commits_window] if commits_window else [1, 6]
        for w in windows_to_try:
            rng = f"HEAD~{w}..HEAD"
            diff_names = run_cmd(["git", "diff", "--name-status", rng])
            cand = []
            for line in diff_names.splitlines():
                if not line.strip():
                    continue
                cols = line.split("\t")
                if len(cols) >= 2:
                    code = cols[0].strip()
                    target = _extract_path(cols[-1])
                    if _is_auditable(target):
                        cand.append((code, target))
            if cand:
                wiki_lines = cand
                commit_range = rng
                print(f"💡 工作区无未提交变更，回溯审计提交区间: {commit_range} ({len(wiki_lines)} 项)")
                break

    if not wiki_lines:
        print("💡 当前工作区及近期提交均无可审计变更。")
        return None

    wiki_stem_index = build_wiki_stem_index()
    files_list = []
    seen_paths = set()
    changed_by_stem = {}

    for code, path in wiki_lines:
        if path in seen_paths or os.path.isdir(path) or "D" in code or not os.path.exists(path):
            continue
        seen_paths.add(path)

        # Conservative self-heal ONLY on dirty uncommitted wiki files
        if not fallback_mode and path.startswith("wiki/") and path.endswith(".md"):
            self_heal_file(path)

        filename = os.path.basename(path)
        label = os.path.splitext(filename)[0]
        if path.startswith(".agents/skills/"):
            label = path[len(".agents/skills/"):].replace("/", "-").replace(".", "-")

        op = "added" if ("A" in code or "?" in code or "U" in code) else "modified"
        if code.startswith("R"):
            op = "modified"

        file_type, tier, department = classify_file(path)
        key = f"{file_type}-{label}"

        try:
            with open(path, "r", encoding="utf-8", errors="replace") as f:
                raw_text = f.read()
        except Exception:
            raw_text = ""

        meta = extract_title_and_excerpt(raw_text, label) if path.endswith(".md") else {
            "title": label,
            "excerpt": "",
            "origin": "",
            "originRawPath": "",
        }
        links = extract_wikilinks(raw_text) if path.endswith(".md") else []

        diff_text = ""
        if op == "modified":
            if fallback_mode:
                diff_text = run_cmd(["git", "diff", commit_range, "--", path])
            else:
                diff_text = run_cmd(["git", "diff", "HEAD", "--", path])

        additions, deletions = count_diff_stats(diff_text, path, op)

        file_item = {
            "key": key,
            "path": path,
            "type": file_type,
            "tier": tier,
            "department": department,
            "op": op,
            "label": label,
            "title": meta["title"],
            "excerpt": meta["excerpt"],
            "origin": meta["origin"],
            "originRawPath": meta["originRawPath"],
            "additions": additions,
            "deletions": deletions,
            "links": links,
        }
        if diff_text:
            file_item["diff"] = diff_text

        files_list.append(file_item)
        changed_by_stem[label.lower()] = file_item

    # Order files by cognitive triage priority: L3 -> L2 -> L1 Concept -> L1 Entity -> Meta
    type_order = {"synthesis": 0, "summary": 1, "concept": 2, "entity": 3, "meta": 4}
    files_list.sort(key=lambda f: (type_order.get(f["type"], 9), 0 if f["op"] == "added" else 1, f["label"]))

    # Build rich multi-tier synapse graph (nodes + directed edges)
    nodes = []
    node_ids = set()
    edges = []
    edge_keys = set()

    graph_files = [f for f in files_list if f["type"] in ("synthesis", "summary", "concept", "entity")]
    for f in graph_files:
        nid = f["label"].lower()
        if nid not in node_ids:
            node_ids.add(nid)
            role = "center" if f["type"] in ("summary", "synthesis") else f["type"]
            nodes.append({
                "id": nid,
                "label": f["label"],
                "title": f["title"],
                "fileKey": f["key"],
                "role": role,
                "type": f["type"],
                "tier": f["tier"],
                "department": f["department"],
                "op": f["op"],
                "external": False,
            })

    # Collect compact wikiIndexMap for all referenced wikilinks (enables contextual hover popovers)
    wiki_index_map = {}

    for f in files_list:
        src_id = f["label"].lower()
        for target in f["links"]:
            if target in wiki_stem_index and target not in wiki_index_map:
                info = wiki_stem_index[target]
                # Read lightweight title + excerpt for external hover preview
                t_title = target
                t_excerpt = ""
                if target in changed_by_stem:
                    t_title = changed_by_stem[target]["title"]
                    t_excerpt = changed_by_stem[target]["excerpt"]
                else:
                    try:
                        with open(info["path"], "r", encoding="utf-8", errors="replace") as tf:
                            t_meta = extract_title_and_excerpt(tf.read(4096), target)
                            t_title = t_meta["title"]
                            t_excerpt = t_meta["excerpt"]
                    except Exception:
                        pass
                wiki_index_map[target] = {
                    "path": info["path"],
                    "title": t_title,
                    "excerpt": t_excerpt,
                    "type": info["type"],
                    "tier": info["tier"],
                    "department": info["department"],
                    "fileKey": changed_by_stem[target]["key"] if target in changed_by_stem else None,
                }

            # Build topology edges between knowledge nodes
            if f["type"] not in ("synthesis", "summary", "concept", "entity"):
                continue
            if target == src_id:
                continue

            if target in changed_by_stem and changed_by_stem[target]["type"] in ("synthesis", "summary", "concept", "entity"):
                ek = (src_id, target)
                if ek not in edge_keys:
                    edge_keys.add(ek)
                    dst_type = changed_by_stem[target]["type"]
                    kind = "vertical" if f["type"] != dst_type else "horizontal"
                    edges.append({
                        "from": src_id,
                        "to": target,
                        "kind": kind,
                        "label": f"{f['tier']} {f['title']} → {changed_by_stem[target]['tier']} {changed_by_stem[target]['title']}",
                    })
            elif f["type"] in ("summary", "synthesis") and target in wiki_stem_index:
                # Include direct 1-hop existing wiki neighbors of new L2/L3 so graph shows real anchoring
                ext_info = wiki_stem_index[target]
                if ext_info["type"] in ("concept", "entity", "synthesis", "summary"):
                    if target not in node_ids:
                        node_ids.add(target)
                        mapped = wiki_index_map.get(target, {})
                        nodes.append({
                            "id": target,
                            "label": target,
                            "title": mapped.get("title", target),
                            "fileKey": None,
                            "path": ext_info["path"],
                            "role": ext_info["type"],
                            "type": ext_info["type"],
                            "tier": ext_info["tier"],
                            "department": ext_info["department"],
                            "op": "existing",
                            "external": True,
                        })
                    ek = (src_id, target)
                    if ek not in edge_keys:
                        edge_keys.add(ek)
                        edges.append({
                            "from": src_id,
                            "to": target,
                            "kind": "anchor",
                            "label": f"锚定至既有知识节点 [[{target}]]",
                        })

    if not nodes and files_list:
        first = files_list[0]
        nodes.append({
            "id": first["label"].lower(),
            "label": first["label"],
            "title": first["title"],
            "fileKey": first["key"],
            "role": "center",
            "type": first["type"],
            "tier": first["tier"],
            "department": first["department"],
            "op": first["op"],
            "external": False,
        })

    # Compute dynamic subtitle while preserving brand title
    syn_files = [f for f in files_list if f["type"] == "synthesis"]
    sum_files = [f for f in files_list if f["type"] == "summary"]
    con_files = [f for f in files_list if f["type"] == "concept"]
    ent_files = [f for f in files_list if f["type"] == "entity"]

    if len(sum_files) == 1 and len(syn_files) == 0:
        subtitle = sum_files[0]["title"]
    elif len(syn_files) == 1 and len(sum_files) == 0:
        subtitle = syn_files[0]["title"]
    else:
        counts = []
        if syn_files:
            counts.append(f"{len(syn_files)} L3")
        if sum_files:
            counts.append(f"{len(sum_files)} L2")
        if con_files:
            counts.append(f"{len(con_files)} Concepts")
        if ent_files:
            counts.append(f"{len(ent_files)} Entities")
        subtitle = " · ".join(counts) if counts else f"{len(files_list)} System/Meta Files"

    telemetry = collect_lint_telemetry([f["path"] for f in files_list])

    manifest_data = {
        "version": "4.0",
        "metadata": {
            "date": time.strftime("%Y-%m-%d"),
            "generatedAt": time.strftime("%Y-%m-%d %H:%M:%S"),
            "title": BRAND_TITLE,
            "subtitle": subtitle,
            "source": sum_files[0]["label"] if sum_files else (syn_files[0]["label"] if syn_files else "wiki-changes"),
            "commitRange": commit_range,
            "fallbackMode": fallback_mode,
            "counts": {
                "total": len(files_list),
                "synthesis": len(syn_files),
                "summary": len(sum_files),
                "concept": len(con_files),
                "entity": len(ent_files),
                "meta": len([f for f in files_list if f["type"] == "meta"]),
                "added": len([f for f in files_list if f["op"] == "added"]),
                "modified": len([f for f in files_list if f["op"] == "modified"]),
            },
            "telemetry": telemetry,
        },
        "files": files_list,
        "wikiIndex": wiki_index_map,
        "synapses": {
            "nodes": nodes,
            "edges": edges,
        },
    }

    manifest_path = "visuals/ingest-auditor/manifest.json"
    os.makedirs(os.path.dirname(manifest_path), exist_ok=True)
    with open(manifest_path, "w", encoding="utf-8") as f:
        json.dump(manifest_data, f, indent=2, ensure_ascii=False)

    print(f"✅ 轻量清单编译完成: {manifest_path} (~{os.path.getsize(manifest_path)/1024:.2f} KB)")
    print(f"🏷️  批次副标题: {subtitle}")
    print(f"📊 拓扑网络生成: {len(nodes)} 个节点, {len(edges)} 条突触回路")
    return manifest_data


def main():
    parser = argparse.ArgumentParser(description="Ingest Auditor 4.0 — Carbon-Silicon Visual Audit Engine")
    parser.add_argument("--build-only", action="store_true", help="Compile manifest.json and exit without starting HTTP server")
    parser.add_argument("--no-open", action="store_true", help="Start HTTP server without auto-opening browser")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help=f"HTTP server port (default: {DEFAULT_PORT})")
    parser.add_argument("--vault", type=str, default=None, help="Target external Cognitive OS vault root directory")
    parser.add_argument("--commits", type=int, default=None, help="Audit last N commits (HEAD~N..HEAD) instead of working tree")
    args = parser.parse_args()
    if args.vault:
        global REPO_ROOT
        REPO_ROOT = os.path.abspath(args.vault)
        os.chdir(REPO_ROOT)

    manifest = build_manifest(commits_window=args.commits)
    if manifest is None or args.build_only:
        return

    server_url = f"http://localhost:{args.port}/visuals/ingest-auditor/index.html"

    class ReusableTCPServer(socketserver.ThreadingTCPServer):
        allow_reuse_address = True
        daemon_threads = True
        request_queue_size = 32

    try:
        httpd = ReusableTCPServer((DEFAULT_HOST, args.port), CustomAuditHandler)
        print(f"✅ 本地安全服务已开启 ({DEFAULT_HOST}:{args.port})")
        server_thread = Thread(target=httpd.serve_forever, daemon=True)
        server_thread.start()
    except OSError:
        print(f"⚠️  端口 {args.port} 已在运行中，直接复用现有服务。")

    print(f"🔗 请用浏览器审阅: {server_url}")
    print("==========================================================")

    if not args.no_open:
        time.sleep(0.4)
        webbrowser.open(server_url)

    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        print("\n👋 审计舱已安全关闭。")


if __name__ == "__main__":
    main()
