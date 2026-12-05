---
title: "Positional Encoding"
type: "concept"
tier: "L1"
tags:
  - deep-learning
  - neural-networks
  - sequence-modeling
origin: "ingest | raw/papers/2017/06/12/attention-is-all-you-need.md"
---

# Positional Encoding

> [!NOTE]
> **Positional Encoding** is a technique used to inject information about the relative or absolute position of tokens in a sequence into their vector representations. Because the Transformer architecture contains no recurrence or convolutions, it processes inputs in a permutation-invariant manner; positional encoding breaks this symmetry.

## Mathematical Formulation

Positional encodings are vectors of the same dimension $d_{\text{model}}$ as the token embeddings, allowing them to be directly summed. The paper utilizes sinusoidal functions of different frequencies:

$$PE_{(pos, 2i)} = \sin\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)$$

$$PE_{(pos, 2i+1)} = \cos\left(\frac{pos}{10000^{2i/d_{\text{model}}}}\right)$$

where:
*   $pos$ is the token position in the sequence.
*   $i$ is the dimension index within the encoding vector.
*   The wavelengths form a geometric progression from $2\pi$ to $10000 \cdot 2\pi$.

## Rationale for Sinusoidal Encodings

### 1. Relative Positions
The authors hypothesized that the sinusoidal formulation would allow the model to easily learn to attend by relative positions. For any fixed offset $k$, the positional encoding at position $pos+k$ can be represented as a linear projection of the encoding at position $pos$:
$$PE_{pos+k} = M_k \cdot PE_{pos}$$
where $M_k$ is a static transformation matrix.

### 2. Extrapolation to Longer Sequences
Unlike learned positional embeddings, which are limited to the maximum sequence length seen during training, sinusoidal encodings are defined for any arbitrary position. This allows the model to potentially extrapolate and generalize to sequence lengths longer than those encountered during training.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [transformer-architecture](transformer-architecture.md) | [self-attention-mechanism](self-attention-mechanism.md) | [attention](../noetic-science/attention.md)
> - **Entities**: [google](../../entities/projects/google.md) | [noam-shazeer](../../entities/people/noam-shazeer.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md)