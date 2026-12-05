---
title: "Attention Is All You Need"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/2017/06/12/attention-is-all-you-need.md"
author: "[[ashish-vaswani]], [[noam-shazeer]], Niki Parmar, Jakob Uszkoreit, Llion Jones, Aidan N. Gomez, Łukasz Kaiser, Illia Polosukhin"
published: 2017-06-12
updated_at: "2026-12-05"
tags:
  - "transformer"
  - "self-attention"
  - "deep-learning"
  - "sequence-modeling"
---

# Attention Is All You Need

> [!ABSTRACT]
> 本 L2 Summary 重编自 Google Brain / Google Research 奠基论文（`arXiv:1706.03762v7`）。论文提出完全摒弃循环（RNN）与卷积（CNN）、仅基于注意力机制的序列转导架构 **[transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md)**，在 WMT 2014 英德/英法翻译上以远低于既有系统的算力刷新 SOTA（英德 `28.4 BLEU`，英法 `41.8 BLEU`），并在小样本/半监督英语成分句法分析（WSJ Section 23）上验证了跨任务泛化能力 [source: attention-is-all-you-need | as-of: 2017-06-12]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（$O(1)$ 最大路径长度与完全并行化）**：用自注意力替代循环层，将任意两位置间的最大信号路径从 $O(n)$（RNN）或 $O(\log_k n)$（扩张卷积）压至 $O(1)$，顺序操作数压至 $O(1)$；只要序列长度 $n < d$（表示维度），自注意力每层计算复杂度 $O(n^2 d)$ 反而低于 RNN 的 $O(n d^2)$。
* **Atom 2（$\sqrt{d_k}$ 缩放防止 Softmax 梯度消失）**：当键维度 $d_k$ 较大时，点积幅度增长会把 Softmax 推入极小梯度饱和区；除以 $\sqrt{d_k}$ 使点积注意力兼得矩阵乘法速度与高维数值稳定性。
* **Atom 3（多头注意力存在“头数甜点区”）**：保持总算力恒定时，单头（$h=1$）因位置平均抑制多子空间关注导致开发集下降 `0.9 BLEU`（`24.9` vs `25.8`），但头数过多（$h=32, d_k=16$）同样退化（`25.4 BLEU`）——过小的 $d_k$ 削弱了点积兼容性表达能力。
* **Atom 4（标签平滑的困惑度-精度悖论）**：设置 $\epsilon_{ls}=0.1$ 会使模型学会“保持适度不确定”，在开发集上**恶化困惑度（PPL `4.67 → 4.92`）**，却显著**提升翻译 BLEU（`25.3 → 25.8`）**。
* **Atom 5（正弦位置编码与可学习位置嵌入近乎等价）**：在 WMT 13 开发集上，正弦编码与可学习位置嵌入几乎无差异（`25.8` vs `25.7 BLEU`，PPL 同为 `4.92`），选择正弦版本核心看重 $PE_{pos+k}$ 可表示为 $PE_{pos}$ 的线性变换及潜在超长序列外推能力。

---

## 🏗️ 1. 架构骨架与三大注意力接口

* **Encoder–Decoder 堆叠**：各由 $N=6$ 个相同层堆叠，隐层维度 $d_{\text{model}}=512$，每个子层外包裹残差连接与层归一化 $\mathrm{LayerNorm}(x + \mathrm{Sublayer}(x))$；位置前馈网络为两层 ReLU 线性变换 $\mathrm{FFN}(x)=\max(0,xW_1+b_1)W_2+b_2$（内层 $d_{ff}=2048$）。两处词嵌入层与 Softmax 前线性层共享权重矩阵，嵌入层权重乘以 $\sqrt{d_{\text{model}}}$。
* **[scaled-dot-product-attention](../../concepts/behavioral-science/scaled-dot-product-attention.md) 与 [multi-head-attention](../../concepts/behavioral-science/multi-head-attention.md)**：
  $$\mathrm{Attention}(Q,K,V)=\mathrm{softmax}\left(\frac{QK^T}{\sqrt{d_k}}\right)V,\quad \mathrm{MultiHead}(Q,K,V)=\mathrm{Concat}(\mathrm{head}_1,\dots,\mathrm{head}_h)W^O$$
  Base 模型取 $h=8,\; d_k=d_v=64$；Big 模型取 $d_{\text{model}}=1024,\; d_{ff}=4096,\; h=16$。
* **三种注意力用途**：① 编码器自注意力（全序列互看）；② 解码器掩码自注意力（在 Softmax 前将非法未来位置设为 $-\infty$ 以维持自回归）；③ 编解码交叉注意力（Query 来自解码器，Key/Value 来自编码器输出）。
* **[positional-encoding](../../concepts/behavioral-science/positional-encoding.md)**：使用几何级数波长（$2\pi$ 至 $10000 \cdot 2\pi$）的正弦/余弦函数与输入嵌入相加。

---

## 📊 2. 复杂度对比与训练配方

| Layer Type | Complexity per Layer | Sequential Operations | Maximum Path Length |
| :--- | :--- | :--- | :--- |
| **Self-Attention** | $O(n^2 \cdot d)$ | $O(1)$ | $O(1)$ |
| **Recurrent (RNN)** | $O(n \cdot d^2)$ | $O(n)$ | $O(n)$ |
| **Convolutional (CNN)** | $O(k \cdot n \cdot d^2)$ | $O(1)$ | $O(\log_k(n))$ |
| **Self-Attention (restricted)** | $O(r \cdot n \cdot d)$ | $O(1)$ | $O(n/r)$ |

* **训练配置**：8×NVIDIA P100 GPU；每批约 `25,000` 源 token + `25,000` 目标 token；Adam（$\beta_1=0.9,\; \beta_2=0.98,\; \epsilon=10^{-9}$）配 Noam 逆平方根学习率调度（$warmup\_steps=4000$）；残差与嵌入 Dropout $P_{drop}=0.1$（EN-DE Big 用 `0.3`，EN-FR Big 用 `0.1`），标签平滑 $\epsilon_{ls}=0.1$；Base 训练 `100K` 步（`12 小时`），Big 训练 `300K` 步（`3.5 天`）；推理时平均最后 5/20 个检查点，Beam Size `4`，长度惩罚 $\alpha=0.6$。

---

## 🏆 3. 定量基准与关键消融（Table 2–4）

### WMT 2014 机器翻译（newstest2014）

| Model | EN-DE BLEU | EN-FR BLEU | Training Cost (FLOPs, EN-DE / EN-FR) |
| :--- | :---: | :---: | :--- |
| **GNMT + RL Ensemble** | `26.30` | `41.16` | $1.8\times 10^{20}$ / $1.1\times 10^{21}$ |
| **ConvS2S Ensemble** | `26.36` | `41.29` | $7.7\times 10^{19}$ / $1.2\times 10^{21}$ |
| **Transformer (base, 65M)** | **`27.3`** | `38.1` | $3.3\times 10^{18}$ |
| **Transformer (big, 213M)** | **`28.4`** | **`41.8`** *(注：§6.1 正文写 `41.0`，Abstract 与 Table 2 为 `41.8`)* | $2.3\times 10^{19}$ |

### 架构消融（newstest2013 dev，无检查点平均，Base = `25.8 BLEU` / `4.92 PPL`）
* **头数与键维（A/B）**：$h=1 \to 24.9$、$h=4 \to 25.5$、$h=16 \to 25.8$、$h=32 \to 25.4$；单独压缩 $d_k=16 \to 25.1$。
* **规模与正则（C/D）**：模型越大越强（$d_{\text{model}}=1024 \to 26.0$，$d_{ff}=4096 \to 26.2$，Big `213M` $\to 26.4$）；关闭 Dropout（$P_{drop}=0.0$）暴跌至 `24.6 BLEU`（PPL `5.77`）；关闭标签平滑（$\epsilon_{ls}=0.0$）PPL 降至 `4.67` 但 BLEU 跌至 `25.3`。
* **跨任务泛化（WSJ Section 23 成分句法分析，Table 4）**：未做任务特化调优的 4 层 Transformer（$d_{\text{model}}=1024$）在仅 40K 句 WSJ 判别式训练下达 **`91.3 F1`**（超越 BerkeleyParser `90.4` 与 Vinyals RNN `88.3`），17M 半监督达 **`92.7 F1`**。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md) | [self-attention-mechanism](../../concepts/behavioral-science/self-attention-mechanism.md) | [scaled-dot-product-attention](../../concepts/behavioral-science/scaled-dot-product-attention.md) | [multi-head-attention](../../concepts/behavioral-science/multi-head-attention.md) | [positional-encoding](../../concepts/behavioral-science/positional-encoding.md) | [attention](../../concepts/noetic-science/attention.md)
> - **Entities**: [google](../../entities/projects/google.md) | [ashish-vaswani](../../entities/people/ashish-vaswani.md) | [noam-shazeer](../../entities/people/noam-shazeer.md) | [neurips](../../entities/projects/neurips.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)