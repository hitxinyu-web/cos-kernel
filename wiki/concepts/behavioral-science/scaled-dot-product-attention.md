---
title: "Scaled Dot-Product Attention"
type: "concept"
tier: "L1"
tags:
  - deep-learning
  - neural-networks
  - attention-mechanism
origin: "ingest | raw/papers/2017/06/12/attention-is-all-you-need.md"
---

# Scaled Dot-Product Attention

> [!NOTE]
> **Scaled Dot-Product Attention** is the core mathematical formulation of attention used in the Transformer architecture. It computes the alignment between queries and keys as a dot product, scaled down to prevent vanishing gradients during training.

## Mathematical Formulation

Given query matrix $Q$, key matrix $K$, and value matrix $V$, the attention output is computed as:

$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$$

where:
*   $Q \in \mathbb{R}^{n \times d_k}$ (Queries of dimension $d_k$)
*   $K \in \mathbb{R}^{m \times d_k}$ (Keys of dimension $d_k$)
*   $V \in \mathbb{R}^{m \times d_v}$ (Values of dimension $d_v$)
*   $\sqrt{d_k}$ is the scaling factor.

## The Necessity of Scaling

The two most common attention mechanisms are **additive attention** and **dot-product attention**. While theoretically similar in complexity, dot-product attention is faster and more memory-efficient as it utilizes highly optimized matrix multiplication. 

However, for large values of $d_k$, dot-product attention without scaling performs worse than additive attention. The authors suspect that:
1.  As $d_k$ increases, the dot products grow large in magnitude.
2.  Large dot products push the $\text{softmax}$ function into regions with extremely small gradients (saturation).
3.  This leads to the **vanishing gradient problem** during backpropagation.

Dividing the dot products by $\sqrt{d_k}$ counteracts this magnitude growth, scaling the dot products to have a variance of $1$ (assuming components of $q$ and $k$ are independent random variables with mean $0$ and variance $1$), which keeps the softmax gradients active.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [transformer-architecture](transformer-architecture.md) | [self-attention-mechanism](self-attention-mechanism.md) | [multi-head-attention](multi-head-attention.md) | [attention](../noetic-science/attention.md)
> - **Entities**: [google](../../entities/projects/google.md) | [noam-shazeer](../../entities/people/noam-shazeer.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md)