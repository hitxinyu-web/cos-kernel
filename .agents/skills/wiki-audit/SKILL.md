---
name: wiki-audit
description: Phase 3 (Audit & Review). Compile git diffs, generate light-weight manifest, run http server, and open visual ingestion auditor.
---

# 🛡️ /wiki-audit
**Phase: Sensory Verification (感感审计)**. 碳硅双向协同审计防线，保障硅基提议的知识结晶和突触连接处于碳基人类的全面审阅和实时纠正下。

## 🛠️ Execution Protocol
1. **Triggering**: Runs after `wiki-ingest` to verify the generated atomic concepts and synapse links.
2. **Analysis & Manifest Generation**:
   - Executes the audit engine to scan the Git diff state.
   - Extracts all added and modified files.
   - Directly embeds `git diff` into the generated `manifest.json`.
   - Parses the newly generated L2 Summary files for `[[wikilinks]]` to automatically build the topological synapses (Nodes & Edges), requiring zero manual coordinates.
3. **Local Web Server**:
   - Launches a local server at `http://localhost:8420`.
   - Opens the dynamic dashboard `visuals/ingest-auditor/index.html` in the browser automatically.
4. **Approve Workflow (协同落锁)**:
   - The user reviews added files, diffs, and the interactive SVG topology.
   - Inject human intuitive corrections in the designated text area.
   - On clicking "Approve Ingestion", sends the carbon intuitive feedback to the server API via POST `/api/approve`.
   - The server physically writes the feedback JSON to `wiki/maintenance/audit_feedback.json`.
   - If the carbon-approved changes include edits to `GEMINI.md`, run `python3 .agents/skills/wiki-lint/scripts/lint.py --lock-schema` to update `wiki/maintenance/schema.lock`.
   - decouples the low-frequency Dream Cycle trigger, which is now invoked directly via the `/wiki-dream` IDE command.

## 🚀 Usage
Simply run the audit engine from the repository root:
```bash
python3 .agents/skills/wiki-audit/audit-engine.py
```
This is fully automated!
