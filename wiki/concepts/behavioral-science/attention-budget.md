---
title: "Attention Budget"
type: "concept"
tier: "L1"
tags:
  - cognitive-load
  - transformer-mechanism
  - behavioral-science
origin: "ingest | raw/clippings/2026/07/18/effective-context-engineering-for-ai-agents.md"
---

# Attention Budget

> [!VISUAL] 🌐 [Agent Fundamentals Training · Budget / Rot Lab](../../../visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html)

> [!NOTE]
> **Attention Budget** is the finite cognitive and computational capacity of an LLM to resolve semantic dependencies and maintain focus across a sequence of tokens during inference. It is the constraint that necessitates **[context-engineering](context-engineering.md)**.

## 🧠 Cognitive Parallels

The attention budget of an LLM mirrors human cognitive architectures:
*   **Working Memory Capacity**: Just as humans have a limited working memory (typically holding $7 \pm 2$ chunks of information), LLMs exhibit a limited capability to resolve all active concepts simultaneously.
*   **[cognitive-load-theory](../noetic-science/cognitive-load-theory.md)**: According to Sweller's CLT, introducing superfluous information (extraneous cognitive load) splits human attention and reduces learning efficiency. In LLMs, flooding the context window with low-signal tokens (e.g., long raw JSON tool outputs) exhausts the attention budget, leading to **[context-rot](context-rot.md)**.

## ⚙️ Mathematical & Structural Root

The attention budget is not just an empirical observation but a consequence of the **[transformer-architecture](transformer-architecture.md)**:
1.  **Quadratic Attention Resolution**: The computation of self-attention requires evaluating $n^2$ relationships for a sequence of $n$ tokens. At very large sequence lengths, the model's ability to weight these associations precisely becomes diluted.
2.  **Noise Accumulation**: Each additional token in the prompt acts as a potential distractor. If the context contains high volumes of irrelevant tokens, the self-attention weights are distributed across a larger, noisier space, reducing focus on the target task.

## 🎯 Optimization Heuristics

To conserve the attention budget:
*   **XML Section Delineation**: Delineating prompts (e.g., `<instructions>`, `<tools>`) guides the self-attention mechanism to easily navigate high-priority instructions.
*   **Tool Compaction**: Clearing or compressing tool output logs once executed, preventing them from permanently draining attention in subsequent turns.
*   **Canonical few-shot selection**: Selecting a few highly representative examples over exhaustive edge-case lists.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [context-engineering](context-engineering.md) | [context-rot](context-rot.md) | [cognitive-load-theory](../noetic-science/cognitive-load-theory.md) | [self-attention-mechanism](self-attention-mechanism.md) | [compaction](compaction.md)
> - **Entities**: [john-sweller](../../entities/people/john-sweller.md) | [anthropic](../../entities/projects/anthropic.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)