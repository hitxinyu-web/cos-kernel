---
title: "Lost in the Middle: How Language Models Use Long Contexts"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/2023/07/10/lost-in-the-middle-how-language-models-use-long-contexts.md"
author: "[[nelson-f-liu]], Kevin Lin, John Hewitt, Ashwin Paranjape, Michele Bevilacqua, Fabio Petroni, [[percy-liang]]"
published: 2023-07-10
updated_at: "2026-12-05"
tags:
  - "long-context"
  - "lost-in-the-middle"
  - "retrieval-augmented-generation"
  - "attention-bias"
---

# Lost in the Middle: How Language Models Use Long Contexts

> [!ABSTRACT]
> 本 L2 Summary 重编自 Stanford / UC Berkeley / Samaya AI 经典论文（`arXiv:2307.03172`，TACL）。论文通过多文档问答（NaturalQuestions-Open，2,655 题）与合成键值检索（75/140/300 对 UUID）两项受控实验，系统揭示了现代 LLM 在长上下文中的 **[lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md)** 与 **[u-shaped-performance-curve](../../concepts/behavioral-science/u-shaped-performance-curve.md)**，并从架构、查询前置、指令微调/规模与开放域 RAG 饱和度四个维度定位了失效边界 [source: lost-in-the-middle-how-language-models-use-long-contexts | as-of: 2023-07-10]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（U 型位置衰减律，严重时可跌破闭卷基线）**：当参数量足够大（$\ge 13\text{B}$）的自回归 LLM 在多文档问答中处理长上下文时，关键信息位于首尾时准确率最高、位于中段时呈显著 U 型暴跌——在 20/30 文档设置下，GPT-3.5-Turbo 中段准确率（`53.8%` / `50.5%`）甚至**低于不给任何文档的闭卷基线（`56.1%`）**。
* **Atom 2（扩窗不等价于提升中段利用率）**：在可同时装入基础窗口与扩展窗口的相同输入下（GPT-3.5-Turbo 4K vs 16K、Claude-1.3 8K vs 100K），扩展窗口版本与标准版本的位置准确率曲线几乎完全重合（差值 $\le 0.3$ 个百分点），证明单纯拉长上下文窗口并不自动缓解中段盲区。
* **Atom 3（双向编码器只在训练长度内免疫，超长外推仍坍塌为 U 型）**：双向 Encoder-Decoder 模型 `Flan-UL2` 在训练编码长度内（$\le 2048$ tokens，10 文档）极度鲁棒（最好与最差位置仅差 **`1.9%`**），但一旦外推至 4K/6K（20/30 文档）仍退化为显著 U 型曲线。
* **Atom 4（Query-Aware 双置查询呈现任务分化：根治精确匹配，无力消除语义 U 型）**：在上下文前后同时放置查询，能把 GPT-3.5-Turbo-16K 在 300 KV 对合成检索中的最差准确率从 **`45.6%` 飙升至 `100%`**；但在需要语义推理的 20 文档 QA 中不仅未能消除 U 型衰减，仅提升首位、反而轻微拉低中尾位置。
* **Atom 5（RAG 读者远早于检索器进入平台期，重排与截断优于盲目增大 $k$）**：在 NaturalQuestions-Open + Contriever 开放域问答中，检索文档数从 `top-20` 增至 `top-50` 虽持续抬高检索召回率，但读者准确率几乎停滞（GPT-3.5-Turbo 仅 `+1.5%`，Claude-1.3 仅 `+1%`）却大幅增加延迟与成本。

---

## 📊 1. 多文档问答核心定量结果（Table 1, 5, 6, 7）

实验设置：2,655 条 NaturalQuestions-Open 段落型问题，1 篇金标准维基片段 + $k-1$ 篇 Contriever 干扰片段（按相关性降序），贪心解码。

| 模型 | Closed-Book | Oracle | 10 文档（首 / 中 / 尾） | 20 文档（首 / 第10位 / 尾） | 30 文档（首 / 第10或15位最低 / 尾） |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **GPT-3.5-Turbo (4K)** | `56.1%` | `88.3%` | `76.8%` / `61.2%` / `62.4%` | `75.8%` / **`53.8%`** / `63.2%` | *(超 4K 窗口)* |
| **GPT-3.5-Turbo (16K)** | `56.0%` | `88.6%` | `76.9%` / `61.0%` / `62.5%` | `75.7%` / **`54.1%`** / `63.1%` | `73.4%` / **`50.5%`** / `63.7%` |
| **Claude-1.3 (8K)** | `48.3%` | `76.1%` | `62.9%` / `58.3%` / `59.7%` | `59.9%` / `56.8%` / `60.1%` | `59.1%` / `54.8%` / `59.9%` |
| **Claude-1.3 (100K)** | `48.2%` | `76.4%` | `63.1%` / `58.3%` / `59.7%` | `59.8%` / `57.0%` / `60.0%` | `59.1%` / `54.9%` / `60.0%` |
| **MPT-30B-Instruct (8K)** | `31.5%` | `81.9%` | `60.2%` / `56.2%` / `59.7%` | `53.7%` / `52.2%` / `56.3%` | `51.6%` / `49.0%` / `54.1%` |
| **LongChat-13B (16K)** | `35.0%` | `83.4%` | `72.1%` / `58.9%` / `58.5%` | `68.6%` / `55.3%` *(第15位 `52.5%`)* / `55.0%` | `66.9%` / `51.3%` *(第25位)* / `55.1%` |

* **GPT-4（8K，500 题随机子集，20 文档，Appendix D）**：绝对准确率最高，但仍呈现明显的 U 型中段衰减；使用无歧义 AmbigQA 子集、随机干扰文档或打乱文档顺序后，U 型曲线均保持稳健。

---

## 🔬 2. 合成 KV 检索与四维根因消融（§3–§5）

1. **合成键值检索（75 / 140 / 300 组随机 128-bit UUID，500 题）**：Claude-1.3 (100K) 在全部长度上近乎满分；GPT-3.5-Turbo (16K) 在 300 对（~15K tokens）中段跌至 **`45.6%`**；LongChat-13B (16K) 在 140 对首位附近出现独特失败模式——倾向输出检索代码而非直接返回 UUID 值。
2. **模型规模与指令微调（§4.3 & Appendix E）**：
   * **规模门槛**：Llama-2 **7B**（base 与 chat）均只表现**近因偏差（Recency-only）**，几乎无首因优势；**13B 与 70B** 才涌现完整首尾双高 U 型曲线（解释了早期 <1B 模型仅观察到近因偏差的原因）。
   * **指令微调 / RLHF**：大幅抬升绝对准确率，并缩小位置落差（MPT-30B 落差由近 `10%` 缩至约 `4%`；Llama-2-13B 由 `20` 个百分点缩至 `10` 个百分点；但 70B 位置偏差缓解甚微），证明指令微调并非 U 型曲线的唯一成因。
3. **评测方法论警示（§6.1）**：传统长上下文论文只报网页语料困惑度（Perplexity）不足以证明有效知识访问，必须报告不同位置间的最好-最差方差。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md) | [u-shaped-performance-curve](../../concepts/behavioral-science/u-shaped-performance-curve.md) | [primacy-recency-bias-in-llms](../../concepts/behavioral-science/primacy-recency-bias-in-llms.md) | [retrieval-augmented-generation](../../concepts/behavioral-science/retrieval-augmented-generation.md) | [transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md) | [self-attention-mechanism](../../concepts/behavioral-science/self-attention-mechanism.md)
> - **Entities**: [nelson-f-liu](../../entities/people/nelson-f-liu.md) | [percy-liang](../../entities/people/percy-liang.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)