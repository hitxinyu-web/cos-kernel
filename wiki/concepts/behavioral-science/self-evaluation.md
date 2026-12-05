---
title: "Self-Evaluation"
type: "concept"
tier: "L1"
tags:
  - self-evaluation
  - critique-loops
  - behavioral-science
origin: "ingest | raw/articles/2026/07/19/harness-design-long-running-apps.md"
---

# Self-Evaluation

> [!NOTE]
> **Self-Evaluation** refers to an agentic system's capability to critique and grade its own outputs. Due to natural model leniency bias when evaluated inline, robust self-evaluation is structured as a multi-agent feedback loop separating the **Generator** from a standalone **Evaluator**.

---

## ⚖️ Leniency Bias & Standalone Evaluation

In single-agent architectures, models exhibit a strong **leniency bias**: when asked to review their own code or design outputs, they confidently declare their work as high-quality, even when it contains layout flaws or stubs. 

To overcome this bias, agent harnesses implement a separated feedback loop:
1.  **Specialization of Critique**: A separate, standalone **Evaluator Agent** is dedicated solely to testing and review.
2.  **Skepticism Calibration**: The Evaluator's prompt is heavily anchored with:
    *   Strict, concrete grading criteria (e.g. Design Quality, Originality, Craft, Functionality).
    *   Few-shot examples with detailed score breakdowns to reduce grade drift across iterations.
3.  **Active Verification**: The Evaluator uses browser automation (e.g., Playwright MCP) to interactively click through, record, and inspect the generator's UI, rather than reviewing static code files.

---

## 🤝 Sprint Contract Negotiation

To align specifications with verifiable testing criteria, the Generator and Evaluator engage in **contract negotiation** before coding begins:
```
           [ High-Level Product Specification ]
                            │
                            ▼
           [ Generator proposes Sprint Contract ]
     (Defines feature details & verification tests)
                            │
                            ▼
           [ Evaluator reviews & edits contract ]
                            │
                            ▼
           [ Repeat iteration until agreement ]
                            │
                            ▼
                  [ Generator runs build ]
```

*   **Objective**: The Generator proposes what it intends to build and how success should be tested. The Evaluator reviews and updates the assertions.
*   **Result**: The contract locks in testable behaviors, preventing the Generator from stubbing out complex database endpoints or leaving layout elements unpolished.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-harness](agent-harness.md) | [compaction](compaction.md) | [react-agent-architecture](react-agent-architecture.md) | [structured-note-taking](structured-note-taking.md)
> - **Entities**: [prithvi-rajasekaran](../../entities/people/prithvi-rajasekaran.md) | [anthropic](../../entities/projects/anthropic.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [harness-design-long-running-apps](../../summaries/behavioral-science/harness-design-long-running-apps.md) | [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [david-wong-claude-code-compaction-reverse-engineered](../../summaries/behavioral-science/david-wong-claude-code-compaction-reverse-engineered.md)