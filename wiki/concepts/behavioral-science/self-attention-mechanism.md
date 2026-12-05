---
title: "Self-Attention Mechanism"
type: "concept"
tier: "L1"
tags:
  - deep-learning
  - neural-networks
  - attention-mechanism
origin: "ingest | raw/papers/2017/06/12/attention-is-all-you-need.md"
---

# Self-Attention Mechanism

> [!NOTE]
> **Self-Attention** (sometimes called intra-attention) is an attention mechanism relating different positions of a single sequence in order to compute a representation of the sequence. It serves as the primary computational mechanism of the Transformer architecture.

## Contrast with Cross-Attention

*   **Self-Attention**: The queries ($Q$), keys ($K$), and values ($V$) all originate from the same source sequence (e.g., the output of the previous encoder layer). It computes dependencies between different words of the same sentence (e.g., resolving pronoun anaphora).
*   **Cross-Attention (Encoder-Decoder Attention)**: The queries ($Q$) originate from the target sequence (previous decoder layer), while keys ($K$) and values ($V$) come from the source sequence (encoder output). It maps alignment between different sequences.

## Computational Benefits

1.  **Context-Aware Representations**: Rather than processing tokens in isolation, self-attention allows a token to dynamically update its embedding based on surrounding tokens in the sequence.
2.  **Global Field of View**: In a single layer, a token can attend to any other token in the sequence regardless of distance, resolving the bottleneck of local window constraints in CNNs and progressive memory decay in RNNs.
3.  **High Parallelizability**: The computation of attention weights for all tokens can be expressed as matrix multiplications, which are easily parallelized on hardware.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [transformer-architecture](transformer-architecture.md) | [multi-head-attention](multi-head-attention.md) | [scaled-dot-product-attention](scaled-dot-product-attention.md) | [attention](../noetic-science/attention.md)
> - **Entities**: [google](../../entities/projects/google.md) | [ashish-vaswani](../../entities/people/ashish-vaswani.md) | [noam-shazeer](../../entities/people/noam-shazeer.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md)