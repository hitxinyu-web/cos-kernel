---
title: "Knowledge wiki with a dynamic workflow (Anthropic Quickstart)"
type: "summary"
tier: "L2"
origin: "ingest | raw/projects/claude-knowledge-wiki/2026/11/22/README.md"
author: "[[anthropic]]"
published: 2026-11-22
tags:
  - "knowledge-wiki"
  - "dynamic-workflow"
  - "multi-agent-systems"
  - "claude-managed-agents"
  - "agent-memory"
---

# Knowledge wiki with a dynamic workflow (Anthropic Quickstart)

> [!NOTE]
> This L2 summary distills Anthropic's official **[claude-managed-agents](../../entities/projects/claude-managed-agents.md)** reference implementation (`managed-agents/knowledge-wiki`) for **[dynamic-workflow-wiki-compilation](../../concepts/behavioral-science/dynamic-workflow-wiki-compilation.md)**—compiling a slow-changing document corpus (worked example: a real take-private M&A data room of SEC EDGAR filings + synthetic internal files) once into a provenance-stamped, conflict-preserving Markdown wiki stored in a versioned memory store, then answering repeated queries read-only.

---

## 💡 Core Value Proposition & Economics

When agents search raw documents directly, every query starts from scratch and cross-document relationships are absent from any single passage. Compiling the corpus once into a wiki changes both accuracy and unit economics:
*   **Accuracy**: A small model (`claude-haiku-5-5`) querying the compiled wiki answers within **1 point** of a larger model (`claude-sonnet-5-5`) searching raw documents, and scores **~3 points higher** than the small model searching raw documents itself.
*   **Cost & Break-Even**:
    *   **Per-query cost**: ~**1/15** the price of the larger model searching raw docs.
    *   **Build cost**: ~**\$19** benchmark average (the recorded `core` tier run of 8 filings / 2.8 MB text took **23 minutes** and cost ~**\$16** at list price).
    *   **Payback horizon**: Pays for itself after ~**240 questions** against the larger-model raw-search baseline.
*   **Best-Fit Domains**: Slow-changing corpora queried repeatedly (M&A due diligence, legal discovery, product documentation support).

---

## 🏗️ Multi-Agent Dynamic Workflow Architecture

The entire build executes in a single Managed Agents session running one **dynamic workflow** orchestrated by a Lead Agent (`prompts/lead_system.md`):
```
[ Lead Agent (Sonnet 5.5) ] ── never reads docs or edits wiki directly; writes & runs workflow
        │
        ├── Phase 1: Parallel Extractors (Haiku 5.5) ── read document batches, file facts + provenance
        │             (Failure policy: retry once; if a batch still fails, abort run to prevent silent omissions)
        ├── Phase 2: Resolver (Haiku 5.5) ── resolves top cross-document gaps flagged by extractors
        ├── Phase 3: Parallel Analyzers (Haiku 5.5) ── Verify → Enrich → Organize against source batches
        └── Phase 4: Solo Organizer (Haiku 5.5) ── merges duplicates, resolves/marks CONFLICT, writes _index.md & SKILL.md
```

After compilation, **Analyst Agents** mount the memory store **read-only** (one session per question) and cite every fact back to its provenance.

---

## 🛡️ Engineering Protocols & Failure Defenses

### 1. Strict Epistemic & Security Boundaries
*   **Data vs. Instructions Isolation**: Every prompt (`lead_system.md`, `analyzer_system.md`, `organizer_system.md`, `baseline_system.md`) treats source documents, tool results, and even existing memory files strictly as *untrusted data*, never instructions—blocking indirect prompt injection from counterparty filings or transcripts.
*   **Fail-Closed Batch Extraction**: If an extractor batch fails twice, the Lead Agent aborts the entire run rather than proceeding to consolidation, because an incomplete wiki silently answers as if missing documents said nothing.
*   **Provenance & Conflict Preservation**: Every fact carries source provenance; superseded figures are kept as dated history (`was X until <date>, per <source>`); irreconcilable discrepancies are preserved verbatim as `CONFLICT: <source A, date> ...; <source B, date> ...`, distinguishing recorded human decisions from agent inferences.
*   **Credential Hygiene**: Agents are forbidden from copying API keys, tokens, or secrets into memory files.

### 2. Concurrency Control in Shared Memory Stores
Because multiple Analyzers write concurrently to `/mnt/memory/` without file deletion primitives:
*   **Add, Not Reshape**: Concurrent Analyzers only perform targeted edits or create new topic files—never merging, renaming, or rewriting whole files.
*   **Read-Back Merge Verification**: After every write, an Analyzer reads the file back; if a peer overwrote its lines, it merges both sets of facts and retries up to 3 rounds (falling back to a linked topic file if contention persists).
*   **Accepted Contention Trade-off**: README notes that on the busiest shared entity page, ~**5%** of filed lines still suffer concurrent overwrite loss—accepted deliberately so figures from different documents land on the same page where agents can spot disagreements.
*   **Solo Organizer & `MOVED TO [[slug]]` Stubs**: Because agents cannot delete files, the solo Organizer merges duplicates or renames files by replacing the old file with a single-line `MOVED TO [[target-slug]]` stub, repointing all `[[old-slug]]` links across the wiki (stubs are stripped post-run).
*   **100 KB File Cap**: Memory store files are capped at 100 KB, requiring dense entity pages and `escalations.md` to split into linked sub-pages on larger corpora.

### 3. Self-Describing Navigation Layer
The Organizer leaves two root navigation artifacts:
*   `_index.md`: Complete domain-grouped catalog (`[[slug]] — one sentence`) read first by querying agents.
*   `SKILL.md`: Concise (<40 lines) operating manual describing folder layout, naming, `CONFLICT`/staleness conventions, and reminding agents to re-verify critical facts against reality.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [dynamic-workflow-wiki-compilation](../../concepts/behavioral-science/dynamic-workflow-wiki-compilation.md) | [agent-memory](../../concepts/behavioral-science/agent-memory.md) | [agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md) | [agent-harness](../../concepts/behavioral-science/agent-harness.md) | [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) | [structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [claude-managed-agents](../../entities/projects/claude-managed-agents.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [anthropic-vs-heart-universe-wiki-synthesis](../../syntheses/behavioral-science/anthropic-vs-heart-universe-wiki-synthesis.md) | [compiled-wiki-tri-pole-architecture-synthesis](../../syntheses/behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)