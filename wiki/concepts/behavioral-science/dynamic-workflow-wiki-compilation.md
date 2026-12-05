---
title: "Dynamic Workflow Wiki Compilation"
type: "concept"
tier: "L1"
origin: "ingest | raw/projects/claude-knowledge-wiki/2026/11/22/README.md"
tags:
  - "dynamic-workflow"
  - "knowledge-wiki"
  - "multi-agent-systems"
  - "provenance"
  - "behavioral-science"
---

# Dynamic Workflow Wiki Compilation

> [!NOTE]
> **Dynamic Workflow Wiki Compilation** is a multi-agent engineering pattern (exemplified by Anthropic's `claude-quickstarts/managed-agents/knowledge-wiki`) that reads a slow-changing document corpus **once** via a staged workflow to compile a provenance-stamped, conflict-preserving Markdown wiki in a versioned memory store, enabling cheap, high-accuracy read-only querying by smaller models.

---

## ⚙️ Four-Stage Pipeline Architecture

A single **Lead Agent** (which never reads source documents or edits the wiki directly) generates and orchestrates a dynamic workflow over predefined sub-agents:

1.  **Extractors (Parallel)**: Process batches of provenance-stamped documents and file raw facts into the shared memory store. Enforces a *fail-closed* rule: if a batch fails after retry, the entire build aborts so the resulting wiki never silently omits missing documents.
2.  **Resolver (Targeted)**: Works through the highest-priority cross-document gaps flagged during extraction.
3.  **Analyzers (Parallel)**: Run a `Verify → Enrich → Organize` pass per batch against source documents (or session transcripts), downgrading unsupported claims, dating facts, and updating `_index.md`.
4.  **Organizer (Solo)**: Runs exclusively after all Analyzers finish to merge duplicates, rename vague slugs, reconcile or explicitly mark `CONFLICT:` entries, and generate root navigation (`_index.md` and `SKILL.md`).

---

## 🔒 Concurrency, Epistemic & Security Mechanics

*   **Add-Not-Reshape + Read-Back Merge**: Concurrent Analyzers never delete, rename, or rewrite whole files; after every write they read the file back and merge if a peer overwrote their changes (falling back to a linked topic file after 3 contention rounds).
*   **Stub-Based Merging (`MOVED TO [[slug]]`)**: In append/edit-only memory stores without file deletion, the solo Organizer collapses duplicates by replacing obsolete files with a single-line `MOVED TO [[target-slug]]` stub and repointing all inbound wikilinks.
*   **Conflict & History Preservation**: Newer observations supersede older ones with dated provenance (`was X until <date>`), while unresolved contradictions are preserved explicitly (`CONFLICT: ...`), preventing an agent's inference from overriding a recorded human decision.
*   **Strict Data/Instruction Separation**: Source files, tool results, and even prior memory pages are treated strictly as untrusted data to defend against indirect prompt injection.
*   **Economic Amortization**: Pays an upfront compilation cost (e.g., ~\$16–\$19 for an M&A data room) to drop per-query cost by ~15× (small model on wiki matching large model on raw search), breaking even at ~240 repeated queries.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-memory](agent-memory.md) | [agent-dreaming](agent-dreaming.md) | [agent-harness](agent-harness.md) | [wiki-architecture](../philosophy-epistemology/wiki-architecture.md) | [structured-note-taking](structured-note-taking.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [claude-managed-agents](../../entities/projects/claude-managed-agents.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [claude-knowledge-wiki-quickstart](../../summaries/behavioral-science/claude-knowledge-wiki-quickstart.md) | [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md)