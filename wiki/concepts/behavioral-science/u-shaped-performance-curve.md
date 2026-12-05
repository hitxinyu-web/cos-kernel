---
title: "U-shaped Performance Curve"
type: "concept"
tier: "L1"
tags:
  - mathematical-modeling
  - context-analysis
  - behavioral-science
origin: "ingest | raw/papers/2023/07/10/lost-in-the-middle-how-language-models-use-long-contexts.md"
---

# U-shaped Performance Curve

> [!NOTE]
> In language model evaluation, a **U-shaped Performance Curve** is the empirical distribution of task accuracy plotted against the relative position of relevant information within the model's input context. It mathematically visualizes the [lost-in-the-middle effect](lost-in-the-middle-effect.md).

## Mathematical & Graphical Representation
```
Accuracy (%)
  ▲
100│  ████                         ████
   │  ████                         ████
   │  │  ██                       ██  │
   │  │   ██                     ██   │
   │  │    ██                   ██    │
 50│  │     ██                 ██     │
   │  │      ███             ███      │
   │  │        ███████████████        │
  0└──┴───────────────┴───────────────┴──►
     Start (0)     Middle (0.5)     End (1.0)
     [Primacy]                      [Recency]
```

*   **X-axis (Position Index)**: Normalized location of the target token sequence/passage, ranging from `0.0` (start of context) to `1.0` (end of context, immediately preceding the generation prompt).
*   **Y-axis (Accuracy Metric)**: Question answering exact match (EM) rate or key-value retrieval success.
*   **Trough (Tension Trough)**: The lowest point of accuracy, typically centered around `0.5` (the exact middle of the context). The drop is often asymmetric, with primacy showing a steeper decline than recency.

## Cognitive Parallel: Serial Position Effect

The U-shaped curve in LLMs is the artificial counterpart to the **Serial Position Effect** in human cognitive psychology:
*   **Primacy Effect**: The tendency to recall items at the beginning of a list because they receive more cognitive processing and are consolidated into long-term memory.
*   **Recency Effect**: The tendency to recall items at the end of a list because they are still present in short-term working memory.

In Transformers, these effects correspond to positional embedding biases and autoregressive generation patterns (where the end of the context is structurally closest to the next-token prediction head).

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [lost-in-the-middle-effect](lost-in-the-middle-effect.md) | [primacy-recency-bias-in-llms](primacy-recency-bias-in-llms.md) | [retrieval-augmented-generation](retrieval-augmented-generation.md) | [transformer-architecture](transformer-architecture.md) | [self-attention-mechanism](self-attention-mechanism.md)
> - **Entities**: [nelson-f-liu](../../entities/people/nelson-f-liu.md) | [percy-liang](../../entities/people/percy-liang.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)