---
title: "Salience Steering Paradox (显著性引导悖论)"
type: "concept"
tier: "L1"
origin: "dream | 2026-11-22"
tags:
  - "agent-memory"
  - "agent-harness"
  - "scaffolding-scarcity"
  - "behavioral-science"
---

# Salience Steering Paradox (显著性引导悖论)

> [!NOTE]
> The **Salience Steering Paradox** describes the empirical divergence between **process steering** and **content filtering rules** across model capability tiers: prompting weaker models on *process* (reading memory before answering and testing theories) substantially boosts performance, whereas imposing narrow *content filtering rules* (e.g., "record only failures") actively degrades frontier models by overriding their native salience judgment [source: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md) | as-of: 2026-11-06] *(was "rigid procedural rules substantially boost weaker models" until 2026-11-22, per [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md))*.

---

## 📊 Empirical Divergence (CL-Bench 1.0)

*   **Weaker Model Boost (Sonnet 4.6)**: Without explicit prompting, Sonnet 4.6 read its memory directory less than half the time and failed to test hypotheses (`0.364`). Prompting it to read memory before answering and test theories nearly doubled its score to **`0.641`**.
*   **Frontier Model Degradation (Opus 4.7 / Opus 5)**: Imposing a narrow memory-writing rule ("record only failures") caused sharp drops in memory gain—**−0.150** on Opus 4.7 and **−0.234** on Opus 5—compared to simply informing the model that a memory folder existed and explaining *what* memory is for.

---

## 🧬 Structural Isomorphism with Scaffolding Scarcity

This paradox is the memory-layer twin of **Scaffolding Scarcity** in **[agent-harness](agent-harness.md)** design (e.g., stripping context resets when moving from Claude Opus 4.5 to 4.6):
*   **Invariants (Keep Permanent)**: Security boundaries (data vs. instruction isolation), epistemic provenance (`origin`, `CONFLICT:`), and human sovereignty gates.
*   **Process Steering (Keep Light & General)**: Reminding models to read memory first, verify claims against sources, and test hypotheses helps older models most; frontier models largely do it unprompted [source: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md) | as-of: 2026-11-06] *(was "helps weaker models without harming frontier ones" until 2026-11-22, per [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md))*.
*   **Content Filtering Rules (Avoid for Frontier Models)**: Narrow quotas dictating *what* to record (e.g., "record only failures") override frontier salience judgment; instead explain **what memory is for**, not rigid content filters [source: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md) | as-of: 2026-11-06] *(was "Temporary Scaffolds: rigid micro-rules dictating how or what to log" until 2026-11-22, per [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md))*.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-memory](agent-memory.md) | [agent-dreaming](agent-dreaming.md) | [agent-harness](agent-harness.md) | [context-engineering](context-engineering.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [lance-martin](../../entities/people/lance-martin.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md)
> - **L3 Syntheses**: [anthropic-vs-heart-universe-wiki-synthesis](../../syntheses/behavioral-science/anthropic-vs-heart-universe-wiki-synthesis.md)