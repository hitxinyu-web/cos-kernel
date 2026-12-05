---
title: "LoRA: Low-Rank Adaptation of Large Language Models"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/2021/06/17/lora-low-rank-adaptation-of-large-language-models.md"
author: "[[edward-hu]], Yelong Shen, Phillip Wallis, Zeyuan Allen-Zhu, Yuanzhi Li, Shean Wang, Lu Wang, Weizhu Chen"
published: 2021-06-17
updated_at: "2026-12-05"
tags:
  - "lora"
  - "peft"
  - "fine-tuning"
  - "efficiency"
---

# LoRA: Low-Rank Adaptation of Large Language Models

> [!ABSTRACT]
> 本 L2 Summary 重编自 Microsoft 奠基论文（`arXiv:2106.09685v2`）。论文提出 **[LoRA（低秩适配）](../../concepts/behavioral-science/lora.md)**：冻结预训练权重 $W_0$，在 Transformer 层内并行注入可训练的低秩分解矩阵 $\Delta W = BA$。在 GPT-3 175B 上，LoRA 将可训练参数与检查点体积压缩 **`10,000×`**（`350 GB → 35 MB`）、训练显存降至 **`1/3`**（`1.2 TB → 350 GB`）、训练提速 **`25%`**，且部署期通过 $W = W_0 + BA$ 显式合并实现**严格零推理延迟**，并在 RoBERTa、DeBERTa XXL、GPT-2 与 GPT-3 上全面匹配或超越全量微调 [source: lora-low-rank-adaptation-of-large-language-models | as-of: 2021-06-17]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（极低内在秩适配律）**：即使面对 $d_{\text{model}}=12,288$ 的 GPT-3 175B，下游任务适配增量 $\Delta W$ 的 **[intrinsic-rank](../../concepts/behavioral-science/intrinsic-rank.md)** 仍极低——在 $\{W_q, W_v\}$ 或 $\{W_q, W_k, W_v, W_o\}$ 上仅取 **$r=1$ 至 $r=4$** 即可打满精度；盲目将 $r$ 增至 `64` 新增的奇异方向几乎全是噪声（Table 6 & Fig. 3：$r=8$ 与 $r=64$ 的首个奇异方向子空间相似度 $\phi > 0.5$，其余方向重叠趋近于零）。
* **Atom 2（广度优先于深度的参数预算分配律）**：在固定可训练参数预算（GPT-3 `18M`）下，将低秩分散注入多个注意力矩阵（$W_q, W_v$ 各 $r=4$ 或四矩阵各 $r=2$，WikiSQL `73.7%` / MNLI `91.3%–91.7%`）显著优于把同等预算集中到单一矩阵的高秩适配（仅 $W_q$ 或 $W_k$ 取 $r=8$ 跌至 `70.4%` / `70.0%`，Table 5）。
* **Atom 3（非主导特征 20× 定向放大机制）**：$\Delta W$ 并非复刻预训练权重 $W$ 的主奇异方向（$\|U^\top W_q V^\top\|_F = 0.32 \ll 21.67$），但远高于随机基线（`0.32` vs `0.02`，`16×`）；在 $r=4$ 时放大系数 $\|\Delta W_q\|_F / \|U^\top W_q V^\top\|_F \approx \mathbf{21.5\times}$，证明 LoRA 是把预训练已学到但未被强调的少量任务特征定向放大 ~20 倍（Table 7）。
* **Atom 4（线性并行合并消除在线推理延迟与序列损耗）**：串行 Adapter 在小批量在线推理（GPT-2 M, Batch=1, Seq=128）上引入 **`+20.7% ~ +30.3%`** 额外延迟（Table 1），Prefix-Tuning 既吃掉可用上下文长度又在长前缀处非单调退化（PreEmbed 超 256 token 暴跌 `63.1% → 55.9%`）；LoRA 合并后**零延迟、零序列损耗**，在极低数据（MNLI-100：`63.8%` vs FT `60.2%`）同样领先。
* **Atom 5（满秩收敛全量微调 + 与 Prefix-Embedding 正交叠加）**：将 LoRA 施加到全部权重并增至满秩即近似恢复全量微调表达力；且 LoRA 与 Prefix-Embedding Tuning（`LoRA+PE`）近似正交，在 WikiSQL 上叠加升至 **`76.2%`**（但与超参敏感的 Prefix-Layer 组合 `LoRA+PL` 反降至 `72.9%`，Table 15）。

---

## 📐 1. 数学重参数化与部署切换

对于冻结权重 $W_0 \in \mathbb{R}^{d\times k}$，施加低秩分解 $B \in \mathbb{R}^{d\times r},\; A \in \mathbb{R}^{r\times k}$（$r \ll \min(d,k)$）：
$$h = W_0 x + \Delta W x = W_0 x + \frac{\alpha}{r} B A x$$
* **初始化与缩放**：$A$ 采用随机高斯初始化、$B=0$，确保训练起始 $\Delta W = 0$；固定超参 $\alpha$（直接设为首个尝试的 $r$，调节 $r$ 时无需重调学习率）；可训练参数量 $|\Theta| = 2 \times \hat{L}_{\text{LoRA}} \times d_{\text{model}} \times r$。
* **任务热切换与局限**：部署时预合并 $W = W_0 + BA$ 实现零延迟；切换任务只需就地减 $BA$ 加 $B'A'$。局限：合并后难以在单个前向 Batch 中混批服务不同下游任务的适配器（若延迟不敏感可取消合并动态路由）。

---

## 📊 2. 跨模型定量基准总览（Tables 1–4, 13–16）

### GPT-3 175B（Table 4 & Table 16；10,000× 参数压缩、3× 显存节省）

| 方法 | 可训练参数 | WikiSQL Acc. | MNLI-m Acc. | SAMSum (R1 / R2 / RL) | MNLI-100（极低数据） |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Full FT** | `175,255.8M` | `73.8%` | `89.5%` | `52.0 / 28.0 / 44.5` | `60.2%` |
| **BitFit / PreEmbed / PreLayer** | `14.2M / 3.2M / 20.2M` | `71.3% / 63.1% / 70.1%` | `91.0% / 88.6% / 89.5%` | `51.3 / 48.3 / 50.8` (R1) | `- / 37.6% / 48.3%` |
| **$\text{Adapter}^{\text{H}}$** | `7.1M / 40.1M` | `71.9% / 73.2%` | `89.8% / 91.5%` | `53.0 / 53.2` (R1) | `-` |
| **LoRA** | **`4.7M / 37.7M`** | **`73.4% / 74.0%`** | **`91.7% / 91.6%`** | **`53.8 / 29.8 / 45.9`** *(4.7M)* | **`63.8%`** |

### 其他主干模型（Tables 2, 3, 13, 14）
* **GLUE 平均分（Table 2）**：$\text{RoBERTa}_{\text{base}}$ LoRA `0.3M` **`87.2`** > FT `86.4`；$\text{RoBERTa}_{\text{large}}$ LoRA `0.8M` **`89.0`** > FT `88.9`；$\text{DeBERTa}_{\text{XXL}}$ LoRA `4.7M` **`91.3`** > FT `91.1`。
* **GPT-2 M / L 生成基准**：E2E BLEU LoRA **`70.4 / 70.4`**（FT `68.2 / 68.5`）；DART BLEU **`47.1 / 47.5`**（FT `46.2 / 47.0`）；WebNLG All BLEU **`55.3 / 57.0`**（FT `46.5 / 55.5`）。

---

## 🔬 3. Section 7 机理实证：秩、权重选择与特征放大（Tables 5–7）

* **Layer 48 投影对照（Table 7，$\|W_q\|_F=61.95$）**：
  * $r=4$ 时：$\|U^\top W_q V^\top\|_F$ 对 $\Delta W_q$ 为 **`0.32`**（对 $W_q$ 主方向 `21.67`，对随机矩阵 `0.02`），$\|\Delta W_q\|_F = 6.91 \implies$ 放大系数 **`21.5×`**；
  * $r=64$ 时：$\|U^\top W_q V^\top\|_F = 1.90$，$\|\Delta W_q\|_F = 3.57 \implies$ 放大系数降至 **`1.88×`**，证实高秩额外方向多为未放大的冗余噪声。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [lora](../../concepts/behavioral-science/lora.md) | [intrinsic-rank](../../concepts/behavioral-science/intrinsic-rank.md) | [peft](../../concepts/behavioral-science/peft.md) | [rank-decomposition](../../concepts/behavioral-science/rank-decomposition.md) | [transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md)
> - **Entities**: [edward-hu](../../entities/people/edward-hu.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [neural-interface-as-hippocampal-adapter](../../syntheses/noetic-science/neural-interface-as-hippocampal-adapter.md)