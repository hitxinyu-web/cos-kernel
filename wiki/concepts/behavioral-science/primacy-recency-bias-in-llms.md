---
title: "Primacy-Recency Bias in LLMs"
type: "concept"
tier: "L1"
tags:
  - attention-mechanisms
  - cognitive-analogs
  - behavioral-science
origin: "ingest | raw/papers/2023/07/10/lost-in-the-middle-how-language-models-use-long-contexts.md"
---

# Primacy-Recency Bias in LLMs

> [!NOTE]
> **Primacy-Recency Bias** in large language models refers to the structural and behavioral tendency to pay greater attention to and retrieve information from the boundaries (the very start and very end) of an input context, while neglecting information in the middle.

## 1. Primacy Bias (Start of Context)

*   **Definition**: The skew towards high recall and retention for tokens situated at the absolute beginning of the context sequence.
*   **Transformer Mechanics**:
    *   Tokens at the start of a sequence establish the base activations and represent the "initial state" of the Transformer's attention layers.
    *   System instructions and task guidelines are typically placed at the beginning, conditioning the model to consistently attend to these tokens across all subsequent layers.

## 2. Recency Bias (End of Context)

*   **Definition**: The skew towards high recall for tokens situated at the end of the context, closest to the output generation head.
*   **Transformer Mechanics**:
    *   In decoder-only autoregressive models, tokens are processed sequentially. The final tokens in the prompt are structurally adjacent to the next-token prediction step.
    *   Relative positional encodings (e.g., RoPE) naturally assign higher attention weights to nearby tokens, making the end of the prompt highly salient during generation.

## Structural Differences from Human Memory

While the resulting U-shaped curve mirrors the human **Serial Position Effect**, the mechanical causes are entirely different:

| Feature | Human Primacy-Recency Bias | Transformer Primacy-Recency Bias |
| --- | --- | --- |
| **Limitation** | Biological working memory capacity and decay | Self-attention dispersion and positional encoding constraints |
| **Primacy Cause** | Rehearsal and consolidation into long-term memory | Constant attention anchoring to sequence start/system prompts |
| **Recency Cause** | Maintenance in active short-term sensory buffer | Physical proximity to the next-token autoregressive generation step |
| **Mitigation** | Repetition, spacing, and mnemonic chunking | Context re-ordering and prompt query duplication |

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [lost-in-the-middle-effect](lost-in-the-middle-effect.md) | [u-shaped-performance-curve](u-shaped-performance-curve.md) | [retrieval-augmented-generation](retrieval-augmented-generation.md) | [transformer-architecture](transformer-architecture.md) | [self-attention-mechanism](self-attention-mechanism.md)
> - **Entities**: [nelson-f-liu](../../entities/people/nelson-f-liu.md) | [percy-liang](../../entities/people/percy-liang.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)