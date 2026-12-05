---
title: "Transformer Architecture"
type: "concept"
tier: "L1"
tags:
  - deep-learning
  - neural-networks
  - sequence-modeling
origin: "ingest | raw/papers/2017/06/12/attention-is-all-you-need.md"
---

# Transformer Architecture

> [!NOTE]
> The **Transformer** is a sequence transduction neural network architecture designed by Google Brain researchers. It relies entirely on **[self-attention](self-attention-mechanism.md)** to compute representations of its input and output, dispensing with sequence-aligned recurrent neural networks (RNNs/LSTMs) or convolutional networks (CNNs).

## Core Design Principles

### 1. Parallelization vs. Sequential Computation
Traditional recurrent models (LSTMs, GRUs) compute representations sequentially along token positions, creating a computational bottleneck at step $t$ that depends on $t-1$. The Transformer processes all token positions simultaneously, unlocking full parallelizability during training.

### 2. Path Length & Long-Range Dependencies
By utilizing self-attention, the maximum path length between any two signals in a sequence is $O(1)$, compared to $O(n)$ in recurrent layers and $O(\log_k(n))$ in convolutional layers. This enables the model to easily capture long-range dependencies regardless of distance.

### 3. Encoder-Decoder Configuration
*   **Encoder Stack**: Maps input sequence to continuous representation matrices. Features multi-head self-attention and position-wise feed-forward networks, wrapped with residual connections and layer normalization.
*   **Decoder Stack**: Auto-regressively generates output sequences. In addition to self-attention and FFN sub-layers, it introduces a cross-attention layer over the encoder's output representations.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [self-attention-mechanism](self-attention-mechanism.md) | [multi-head-attention](multi-head-attention.md) | [scaled-dot-product-attention](scaled-dot-product-attention.md) | [positional-encoding](positional-encoding.md) | [attention](../noetic-science/attention.md)
> - **Entities**: [google](../../entities/projects/google.md) | [ashish-vaswani](../../entities/people/ashish-vaswani.md) | [noam-shazeer](../../entities/people/noam-shazeer.md) | [neurips](../../entities/projects/neurips.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md)