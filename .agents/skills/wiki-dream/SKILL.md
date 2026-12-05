---
name: wiki-dream
description: Phase 3 (Consolidation). Execute the dual-engine offline replay cycle (backward verification + forward emergence) to consolidate high-level insights.
---

# 🌙 /wiki-dream
**Phase: Molecular Bonding & Backward Grounding (双向离线巩固)**. 模拟生物睡眠中的双向记忆整合：先向后核验纠偏，再向前跨域缝合，并维护顶层热记忆。

## 🛠️ Execution Protocol

0. **Stage 0 · Load Feedback (直觉加载)**: Check `wiki/maintenance/audit_feedback.json` for recent carbon corrections and load them as alignment constraints.
0.5. **Stage 0.5 · Backward Verification (向后校验防漂移)**:
   - *Optional Subagent Prompt*: For deep multi-file verification passes, spawn read-only `research` subagents with `.agents/skills/wiki-ingest/prompts/verifier.md` and integrate fixes as Solo Organizer (`.agents/skills/wiki-ingest/prompts/organizer.md`).
   - *Purpose*: Memory notes and syntheses can be wrong from the start or drift over time; dreaming is the offline pass to look backward and correct them against ground truth.
   - *Selection Criteria* (judge scope by impact; **do not use fixed node counts**): recently written or modified L3 syntheses and concept nodes; assertions wrapped in `> [!INSIGHT]`; claims cited in `wiki/memory-hot.md`; high-degree hub nodes.
   - *Ground-Truth Chain*: Trace `Assertion → cited L2 summary → raw/ source`. For claims about session decisions or operational rules, verify against `wiki/log.md` and Antigravity session transcripts (`~/.gemini/antigravity/brain/*/.system_generated/logs/transcript.jsonl`).
   - *Remediation*:
     - Verified accurate → add/tighten inline `[source | as-of]` or `[[l2-slug]]` citation.
     - Drift or misattribution found → correct in place while preserving history (`was <old> until <YYYY-MM-DD>, per [[source]]`).
     - Unresolvable contradiction → preserve both sides as `CONFLICT: <A, date> …; <B, date> …` and register in `wiki/escalations.md`.
1. **Stage 1 · Pattern Extraction (模式提取)**: Analyze recent `wiki/log.md` entries and `wiki/hippocampus-buffer.md` to extract underlying first principles and proto-nodes.
2. **Stage 2 · Cross-Domain Collision (跨域碰撞)**: Traverse `wiki/index.md` + `ripgrep`/glob (and optionally `notebooklm-mcp` across `COS:*` notebooks) with adaptive `[[halting-policy]]`:
   - *Hop 1*: Broad search for directly related nodes.
   - *Hop 2+*: Search for latent associations *between* previous hop results.
   - *Halting Criteria*: Stop when Semantic Delta drops below significance or hub nodes reach a fixed point.
3. **Stage 3 · Concept Synthesis (概念合成)**: Promote validated proto-nodes from `wiki/hippocampus-buffer.md` to formal nodes and **remove promoted signals from the buffer**; generate the L3 Synthesis (`origin: "dream | YYYY-MM-DD"`), strictly applying Mandatory Node Traversal.
3.5. **Stage 3.5 · Hot-Memory Promotion / Demotion (热层升降级)**: Refresh `wiki/memory-hot.md`—promote audited active focus, verified operating rules, and Top 3 open conflicts from `wiki/escalations.md`; demote cold details back to `wiki/` leaving links behind. Enforce `≤80 lines / ≤6 KB` and `[[link]] + verified: YYYY-MM-DD` provenance on every bullet.
4. **Stage 4 · Maintenance, Self-Healing & Verification (维护、自愈与核对)**:
   - **Signal Decay (信号衰减)**: Prune stale, long-unreferenced signals from `wiki/hippocampus-buffer.md`.
   - **Thin-Node Thickening (薄节点加厚)**: Inspect nodes created within the last 24 hours; if thin (<3 paragraphs), enrich them incrementally from verified sources.
   - **Immune Audit**: Run `python3 .agents/skills/wiki-lint/scripts/lint.py --report` and fix issues introduced in this cycle. `schema_drift` must PASS (never edit `GEMINI.md` during a dream cycle).
5. **Stage 5 · Verify & Pack (体检与同步)**: Run `python3 bin/cos.py lint --vault .` (and optionally `python3 bin/cos.py nlm-pack` to refresh `COS-DIGEST` bundles for NotebookLM).
6. **Stage 6 · Dream Report & Audit Gate (梦境报告与直觉落锁)**:
   - Write the dream report (`wiki/maintenance/YYYY/MM/dream-report-YYYY-MM-DD.md`), which **MUST** include both **"💡 涌现洞察 (Emergent Insights)"** and **"🔗 新突触连接 (Synaptic Links)"** sections. Every dream-generated node must carry `origin: "dream | YYYY-MM-DD"`.
   - Launch `wiki-audit` (`python3 .agents/skills/wiki-audit/audit-engine.py`) for carbon visual review and sign-off. If the dream report includes a schema evolution proposal (`wiki/maintenance/YYYY/MM/schema-proposal-YYYY-MM-DD.md`), present it here for carbon approval.
