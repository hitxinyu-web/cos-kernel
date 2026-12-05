---
title: "Multi-Head Attention"
type: "concept"
tier: "L1"
tags:
  - deep-learning
  - neural-networks
  - attention-mechanism
origin: "ingest | raw/papers/2017/06/12/attention-is-all-you-need.md"
---

# Multi-Head Attention

> [!NOTE]
> **Multi-Head Attention** is an enhancement to self-attention where the model linearly projects queries, keys, and values multiple times into lower-dimensional representation subspaces, performing attention in parallel before concatenating and projecting the outputs.

## Mathematical Formulation

Instead of performing a single attention function with $d_{\text{model}}$-dimensional queries, keys, and values, the inputs are projected $h$ times with learned linear projections:

$$\text{MultiHead}(Q, K, V) = \text{Concat}(\text{head}_1, \dots, \text{head}_h)W^O$$

where:
$$\text{head}_i = \text{Attention}(QW_i^Q, KW_i^K, VW_i^V)$$

The projection parameter matrices are:
*   $W_i^Q \in \mathbb{R}^{d_{\text{model}} \times d_k}$ (Query projection matrix for head $i$)
*   $W_i^K \in \mathbb{R}^{d_{\text{model}} \times d_k}$ (Key projection matrix for head $i$)
*   $W_i^V \in \mathbb{R}^{d_{\text{model}} \times d_v}$ (Value projection matrix for head $i$)
*   $W^O \in \mathbb{R}^{h d_v \times d_{\text{model}}}$ (Final output projection matrix)

In the standard Transformer base model, $h = 8$ parallel heads are used, with $d_k = d_v = d_{\text{model}}/h = 64$.

## Key Cognitive & Computational Advantages

### 1. Representation Subspaces
A single attention head averages attention weights across the sequence, which can inhibit the model's ability to focus on different aspects of relationships simultaneously. Multi-head attention allows the model to jointly attend to information from different representation subspaces at different positions. For instance, one head might focus on syntactic relationships (e.g. subject-verb agreement), while another focuses on semantic references (e.g. pronoun resolution).

### 2. Computational Complexity
Because the dimension of each head is reduced to $d_k = d_{\text{model}}/h$, the total computational cost of multi-head attention is roughly equivalent to single-head attention with full dimensionality (e.g., $O(n^2 \cdot d)$), while providing a much richer feature space.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [transformer-architecture](transformer-architecture.md) | [self-attention-mechanism](self-attention-mechanism.md) | [scaled-dot-product-attention](scaled-dot-product-attention.md) | [attention](../noetic-science/attention.md)
> - **Entities**: [google](../../entities/projects/google.md) | [noam-shazeer](../../entities/people/noam-shazeer.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md)