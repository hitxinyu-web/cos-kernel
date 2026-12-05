---
title: Operations Workflow
date: 2026-04-06
type: workflow
tags:
- process
- automation
- ops
tier: L1
origin: dream | 2026-05-18
---
# Operations Workflow

> [!NOTE]
> The Operations Workflow defines the lifecycle of information as it flows from the external world into the permanent knowledge base.

## 🔄 The Four core operations

### 1. Pre-Ingest (File Management)
The "Arrival" gate. Every new file must be correctly filed before being processed.
- **Trigger**: New file in `raw/inbox/`.
- **Naming**: `kebab-case` and metadata-based filenames.
- **Taxonomy**: Stored by Category and Hierarchical Date (YYYY/MM/DD).
- **Goal**: Ensure the "Raw Layer" is a clean and searchable library.

### 2. Ingest (Information Processing)
The "Cognitive" gate. Turning data into synthesized knowledge.
- **Step 1**: Analyze source content.
- **Step 2**: Create/Update a **Summary Page**.
- **Step 3**: Perform **Ripple Updates** - create atomized atomic concept/entity pages if needed.
- **Step 4**: Update Navigation (Index & Log).

### 3. Query (Active Synthesis)
The "Recall" gate. Using the accumulated knowledge to answer questions.
- **Step 1**: Check the Index.md for relevance.
- **Step 2**: Synthesize an answer citing existing wiki pages.
- **Step 3**: Optional - Save the answer back into the wiki as a persistent page.

### 4. Lint (Wiki Health)
The "Maintenance" gate. Periodic quality control.
- **Contradictions**: Flag when new sources challenge old summaries.
- **Orphans**: Find pages with no inbound/outbound links.
- **Data Gaps**: Identify missing concept pages or incomplete research arcs.
- **Cross-references**: Ensure bidirectional linking.

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [andrej-karpathy](../../entities/people/andrej-karpathy.md) | [vannevar-bush](../../entities/people/vannevar-bush.md)
> - **Concepts**: [wiki-architecture](wiki-architecture.md) | [operations-workflow](operations-workflow.md) | [knowledge-persistence](knowledge-persistence.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md)
> - **L3 Syntheses**: [llm-wiki-synthesis](../../syntheses/philosophy-epistemology/llm-wiki-synthesis.md)