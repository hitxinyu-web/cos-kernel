---
title: "Borges Map Trap (博尔赫斯地图陷阱)"
type: "concept"
tier: "L1"
origin: "dream | 2026-11-22"
tags:
  - "agent-memory"
  - "wiki-architecture"
  - "information-density"
  - "behavioral-science"
---

# Borges Map Trap (博尔赫斯地图陷阱)

> [!NOTE]
> The **Borges Map Trap** (named after Jorge Luis Borges's *On Exactitude in Science*) is a failure mode of compiled **[agent-memory](agent-memory.md)** and **[wiki-architecture](../philosophy-epistemology/wiki-architecture.md)** in which a synthesized knowledge representation expands to equal or exceed the size of the raw source corpus—losing abstraction value while multiplying maintenance and attention costs.

---

## 🔬 Empirical Evidence

*   **Harvey LAB Benchmark (Anthropic, Nov 2026)**: When compiling a 10-document corpus (`115 KB`), Claude's wiki expanded to **68 pages, 255 links, and `203 KB` (`1.77×` the raw corpus)**, with several unlinked orphan pages. Because the underlying task mostly required single-document text lookup, the bloated wiki abstracted nothing and offered zero accuracy gain over direct search.
*   **Contrast with High-Value Synthesis**: On a 24-question M&A benchmark where >50% of criteria required combining facts across multiple documents plus arithmetic/judgment, a compiled wiki outperformed raw search **87% vs. 73%** and saved ~20,000 tokens per query when paired with search.

---

## 🛡️ Architectural Safeguards

1.  **Compression Ratio Monitoring**: Track `Size(Wiki) / Size(Raw)` and flag L2 summaries that merely paraphrase single documents instead of extracting predictive atoms.
2.  **Task-Fit Gating**: Reserve wiki compilation for slow-changing corpora queried repeatedly with cross-document synthesis demands; use direct transcript/document search for one-off single-document lookups.
3.  **Information Density Escalation**: When markdown prose grows unwieldy, escalate to higher **[information-density](../noetic-science/information-density.md)** representations (structured tables, Mermaid topology, or interactive **[neural-artifacts](../noetic-science/neural-artifacts.md)**) rather than adding verbose pages.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-memory](agent-memory.md) | [agent-dreaming](agent-dreaming.md) | [wiki-architecture](../philosophy-epistemology/wiki-architecture.md) | [information-density](../noetic-science/information-density.md) | [attention-budget](attention-budget.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [lance-martin](../../entities/people/lance-martin.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md)
> - **L3 Syntheses**: [anthropic-vs-heart-universe-wiki-synthesis](../../syntheses/behavioral-science/anthropic-vs-heart-universe-wiki-synthesis.md)