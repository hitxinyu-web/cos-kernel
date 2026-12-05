---
title: "AI 101: Your Ultimate Guide to Attention: Mechanism, QKV, and KV Cache"
type: "summary"
tier: "L2"
origin: "ingest | raw/clippings/2026/05/14/ai-101-guide-to-attention-qkv-kv-cache.md"
author: "[[alyona-vert]]"
published: 2026-05-14
updated_at: "2026-12-05"
tags:
  - "attention-mechanism"
  - "qkv-projection"
  - "kv-cache"
  - "transformer-architecture"
---

# AI 101: Your Ultimate Guide to Attention: Mechanism, QKV, and KV Cache

> [!NOTE]
> 本 L2 Summary 重编自 Turing Post 专栏作者 **[alyona-vert](../../entities/people/alyona-vert.md)** 的注意力机制全景指南。文章串起了从 Bahdanau/Luong 对齐到 Transformer QKV、**[kv-cache](../../concepts/behavioral-science/kv-cache.md)** 显存瓶颈与压缩谱系（MQA/GQA/CLA/MLA）、2026 年五类前沿长上下文稀疏/低秩变体，以及“注意力是优先级路由计算而非人类理解”的认识论边界 [source: ai-101-guide-to-attention-qkv-kv-cache | as-of: 2026-05-14]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（为何必须拆分 Q/K/V 而非复用单一嵌入）**：单个 Token 在同一步同时扮演“检索发起者（$Q$）”、“被匹配标签（$K$）”与“信息载荷（$V$）”三重角色；若不经独立线性投影拆解，三种语义会坍缩至同一向量空间而丧失路由灵活性。
* **Atom 2（KV Cache 是 API Prompt Caching 降价 90% 的底层物理机制）**：自回归解码只复用历史 Token 的 $K$、$V$（无需历史 $Q$），API 厂商在跨请求间持久化 KV 状态可使命中缓存的输入成本最高下降 **`90%`**；但代价是显存随序列长度、批大小、层数与注意力头数线性膨胀。
* **Atom 3（现代注意力演进的主战场已从“算力”转向“超长上下文 KV 显存压缩”）**：长推理链与 Agent 记忆驱动架构向共享与低秩压缩演进——CLA 跨层共享较 MQA/GQA 再省最高 **`2×`** KV 显存，DeepSeek-V2 首创的 MLA 将 KV 压入低秩潜空间实现 **`93.3%`** 显存削减。
* **Atom 4（2026 前沿长上下文变体沿“核心路由 / 头级稀疏 / 块级稀疏 / 潜空间合并 / 低秩修正”五路分化）**：包括 Elastic Core-Periphery、MISA、BFLA、LCA 与 LRKV，共同目标是在超长上下文下兼顾轻量推理速度与上下文保真。
* **Atom 5（注意力 ≠ 理解，无法保证事实一致性）**：注意力只是高维相关性加权路由；面对不存在的前提（如读完“红球在桌下”被问“蓝气球在哪”），注意力本身不具备人类式的常识与矛盾觉察。

---

## ⚙️ 1. 历史演进与 QKV 计算流

1. **演进主线**：固定长度上下文向量瓶颈 → **Bahdanau 等（2014）** 软对齐动态加权 → **Luong 等（2015）** Global/Local 窗口与 Input-feeding → **Vaswani 等（2017）** 纯自注意力 [transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md) 与 QKV 范式（分词拆单位 → 嵌入构几何 → 注意力让几何交互）。
2. **标准计算**：$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V$，经 $\sqrt{d_k}$ 缩放防 Softmax 过锐、解码器因果掩码保自回归；[MHA](../../concepts/behavioral-science/multi-head-attention.md) 并行捕获局部、长程与结构子空间。

---

## 💾 2. KV Cache 压缩谱系与 2026 前沿变体

| 机制类别 | 代表方法 | 核心压缩/加速原理 |
| :--- | :--- | :--- |
| **头/层共享与潜空间压缩** | **MQA / GQA / CLA / MLA** | MQA 全查询头共享 1 组 KV；GQA 分组共享平衡精度；**CLA** 跨相邻层共享（较 MQA/GQA 省最高 **`2×`**）；**MLA**（DeepSeek-V2）低秩潜向量压缩（KV 减 **`93.3%`**） |
| **视觉近线性路由** | **Elastic Core-Periphery** | 高分 ViT 中 Patch 仅与少量“核心 Token”交互、核心间全互联，将复杂度从二次压向线性 |
| **动态稀疏路由** | **MISA / BFLA** | **MISA** 用粗块统计路由仅激活少量关键头做精细检索；**BFLA** 按块轴初筛重要区块后再做全 Token 注意力 |
| **潜空间/低秩进阶** | **LCA / LRKV** | **LCA** 在 MLA 潜空间合并相似语义并用锚点保留位置；**LRKV** 共享主 KV 再叠加头专属低秩修正 |

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [self-attention-mechanism](../../concepts/behavioral-science/self-attention-mechanism.md) | [multi-head-attention](../../concepts/behavioral-science/multi-head-attention.md) | [scaled-dot-product-attention](../../concepts/behavioral-science/scaled-dot-product-attention.md) | [kv-cache](../../concepts/behavioral-science/kv-cache.md) | [positional-encoding](../../concepts/behavioral-science/positional-encoding.md) | [transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md) | [tokens](../../concepts/behavioral-science/tokens.md)
> - **Entities**: [alyona-vert](../../entities/people/alyona-vert.md) | [ashish-vaswani](../../entities/people/ashish-vaswani.md) | [noam-shazeer](../../entities/people/noam-shazeer.md)