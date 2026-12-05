---
title: 'Lineage Purity: Navigational Scoping'
type: concept
tier: L1
tags:
- architecture
- integrity
- navigation
origin: dream | 2026-05-18
---
# 🛡️ Lineage Purity

## 📌 Definition
**Lineage Purity** is a structural rule in the LLM-Wiki that ensures a clear distinction between "what a single document says" and "what the entire system knows."

## 📜 The Rule
1. **L2 Summary Targeting**: Footnote links in an L2 summary must ONLY include concepts or entities directly derived from that specific source.
2. **Navigational Scope**: 
   - **Horizontal (Nodes)**: No cross-linking to entities/concepts NOT found in the source.
   - **Vertical (Tiers)**: Only link upwards to the L3 Syntheses that encompass the summary.

## 🗝️ Objective
To maintain the integrity of evidence trails, allowing users and agents to trace exactly where a specific piece of knowledge originated without contamination from the rest of the wiki.

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [wiki-architecture](wiki-architecture.md) | [operations-workflow](operations-workflow.md)

> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [llm-wiki-synthesis](../../syntheses/philosophy-epistemology/llm-wiki-synthesis.md)