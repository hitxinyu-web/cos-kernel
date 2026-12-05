---
title: "KV Cache"
type: "concept"
tier: "L1"
tags:
  - transformer-inference
  - optimization
  - behavioral-science
origin: "ingest | raw/clippings/2026/05/14/ai-101-guide-to-attention-qkv-kv-cache.md"
---

# KV Cache

> [!NOTE]
> **Key-Value Cache (KV Cache)** is an inference acceleration mechanism in Transformer architectures. By storing Key ($K$) and Value ($V$) vectors of historical tokens in GPU VRAM during autoregressive decoding, it avoids redundant quadratic computations.

---

## ⚙️ The Compute Bottleneck

Autoregressive text generation produces one token at a time. During the generation of the $N$-th token:
*   **Without Cache**: The model must recompute the QKV projections for all preceding $N-1$ tokens from scratch. This introduces quadratic compute complexity ($\mathcal{O}(N^2)$), causing latency to spike as sequence length grows.
*   **With Cache**: Keys ($K$) and Values ($V$) from preceding steps are stored. The model computes $Q$, $K$, and $V$ *only* for the newly generated token, comparing its Query ($Q$) against the cached $K$ and $V$ values. This reduces computing complexity to $\mathcal{O}(N)$ per step.

---

## 💾 The Memory Bottleneck (VRAM Footprint)

The primary trade-off of KV caching is memory. The total cache size in bytes scales according to:

$$\text{KV Cache Size} = 2 \times \text{Batch Size} \times \text{Sequence Length} \times \text{Number of Layers} \times \text{Number of Heads} \times \text{Head Dimension} \times \text{Bytes per Parameter}$$

For massive models running high batch sizes or very long contexts, the cache size quickly exceeds GPU memory limits, prompting the need for optimization architectures.

---

## 🚀 KV Cache Optimization Architectures
```
Multi-Head Attention (MHA)    Multi-Query Attention (MQA)    Grouped-Query Attention (GQA)
    Q Q Q Q Q Q Q Q                 Q Q Q Q Q Q Q Q                 Q Q Q Q Q Q Q Q
    │ │ │ │ │ │ │ │                 │\│/│\│/│\│/│\│                 │\│/│\│/ │\│/│\│
    K K K K K K K K                        K                               K   K
    V V V V V V V V                        V                               V   V
 (One KV Head per Q Head)         (One KV Head total)             (One KV Head per Group)
```

1.  **MQA (Multi-Query Attention)**: Shares a single KV head across all Query heads. Reduces cache size to a fraction but can slightly limit model quality.
2.  **GQA (Grouped-Query Attention)**: Groups Query heads (e.g. 8 heads per group) to share a single KV head. Offers MQA-level speed with minimal quality loss.
3.  **CLA (Cross-Layer Attention)**: Shares KV activations vertically across adjacent Transformer layers, saving up to 2x cache memory.
4.  **MLA (Multi-Head Latent Attention)**: Compresses the KV vectors into a low-rank latent space during generation, decompressing them on the fly (DeepSeek-V2/V3), reducing cache footprint by over 93%.
5.  **LCA (Latent-Condensed Attention)**: Compresses vectors semantically while retaining positional anchors.
6.  **LRKV (Low-Rank Key-Value)**: Uses a single shared KV representation with small low-rank head-specific adjustments.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [self-attention-mechanism](self-attention-mechanism.md) | [multi-head-attention](multi-head-attention.md) | [scaled-dot-product-attention](scaled-dot-product-attention.md) | [transformer-architecture](transformer-architecture.md) | [attention-budget](attention-budget.md)
> - **Entities**: [alyona-vert](../../entities/people/alyona-vert.md) | [anthropic](../../entities/projects/anthropic.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [ai-101-guide-to-attention-qkv-kv-cache](../../summaries/behavioral-science/ai-101-guide-to-attention-qkv-kv-cache.md) | [attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)