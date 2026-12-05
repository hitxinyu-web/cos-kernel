---
title: "Why Language Models Hallucinate"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/2025/09/04/why-language-models-hallucinate.md"
author: "[[adam-tauman-kalai]], Ofir Nachum, Santosh S. Vempala, Edwin Zhang"
published: 2025-09-04
updated_at: "2026-12-05"
tags:
  - "llm-hallucination"
  - "computational-learning-theory"
  - "is-it-valid"
  - "uncertainty-calibration"
  - "openai"
---

# Why Language Models Hallucinate

> [!NOTE]
> 本 L2 Summary 重编自 OpenAI & Georgia Tech 计算学习理论论文（`arXiv:2509.04664`）。论文打通了无监督密度估计（预训练）与有监督二分类（**[IIV](../../concepts/behavioral-science/is-it-valid.md)**）的数学归约，证明**即便训练语料 100% 无错误，经交叉熵校准的基座模型也必然因统计复杂度与表示局限产生幻觉**；随后从社会技术（Socio-technical）视角揭示幻觉在后训练中久治不愈的真正元凶——**主流榜单几乎清一色采用惩罚弃权的 0–1 二元评分，迫使模型永远处于“应试蒙题模式”** [source: why-language-models-hallucinate | as-of: 2025-09-04]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（生成比判别更难，且仅“经交叉熵校准的基座模型”必然产生幻觉）**：定理 1 证明任何语言模型的生成错误率满足 $\operatorname{err} \ge 2\cdot\operatorname{err}_{\mathrm{iiv}} - \frac{\max_c|\mathcal{V}_c|}{\min_c|\mathcal{E}_c|} - \delta$；由于标准交叉熵损失在局部最优处满足 $\delta = \left|\frac{d}{ds}\mathcal{L}(\hat{p}_s)\big|_{s=1}\right| \approx 0$，校准恰恰是幻觉的统计根源（反证：不校准的查表+IDK 模型可以零幻觉，但这并非预训练密度估计目标）。
* **Atom 2（任意事实的幻觉下界等于训练语料的“孤例率” $\operatorname{sr}$）**：对缺乏简洁规律的任意事实（如普通人生日），即便训练数据中允许输出 `IDK`，定理 2 仍以 $\ge 99\%$ 概率给出紧致双边界——基于 Good-Turing 缺失质量估计，**若 20% 的此类事实在预训练语料中仅出现一次，校准基座模型的幻觉率至少约为 20%**。
* **Atom 3（二元 0–1 评分使“弃权”在数学上严格次优，RAG 亦无法豁免）**：观察 1 证明在任意后验信念 $\rho_c$ 下，只要评分器对 `IDK` 给 0 分、答对给 1 分，最优期望策略永远不是弃权（表 2 审计显示 **9/10 主流榜单**全为无 IDK 分的二元评分）；**即便引入搜索/RAG，只要检索未能给出高确定性答案，二元评分仍奖励模型编造蒙猜**。
* **Atom 4（仅靠新增独立“幻觉评测榜”注定失败）**：2025 AI Index 显示独立幻觉榜单难以在社区获得主流影响力；只要主导排行榜的通用主评测（GPQA、MMLU-Pro、SWE-bench、HLE 等）继续惩罚诚实表达不确定性，优化主榜的模型就会在激励上系统性压倒诚实弃权模型。
* **Atom 5（显式置信阈值 + 行为校准可统一所有风险偏好）**：在**现有主评测**指令中明示置信阈值 $t$（答对 `+1`、IDK `0`、答错罚 $-t/(1-t)$，如 $t=0.5\Rightarrow -1,\; t=0.75\Rightarrow -2,\; t=0.9\Rightarrow -9$），答复优于弃权当且仅当内部正确概率 $>t$；由此可客观审计模型的**行为校准（Behavioral Calibration）**，且无需模型口头吐出不自然的概率数字。

---

## 🔬 1. 预训练错误的三条核心定理（§3）

模型在可信字符串集合 $\mathcal{X} = \mathcal{E} \cup \mathcal{V}$ 上拟合无噪训练分布 $p$（$p(\mathcal{E})=0$），将生成模型阈值化为二分类器 $\hat{f}(c,r)=+$ 当且仅当 $\hat{p}(r\mid c) > 1/\min_c|\mathcal{E}_c|$，即构成 **Is-It-Valid (IIV)** 归约（分析不依赖 Transformer 或自回归假设，适用于一般密度估计）：

1. **Theorem 1（带提示的 IIV 归约）**：
   $$\operatorname{err} \ge 2\cdot\operatorname{err}_{\mathrm{iiv}} - \frac{\max_c|\mathcal{V}_c|}{\min_c|\mathcal{E}_c|} - \delta,\quad \delta = \left|\hat{p}(\mathcal{A}) - p(\mathcal{A})\right| = \left|\frac{d}{ds}\mathcal{L}(\hat{p}_s)\Big|_{s=1}\right|$$
2. **Theorem 2（任意事实与孤例率 $\operatorname{sr}=|\mathcal{S}|/N$，99% 置信度双边紧界）**：
   $$\operatorname{sr} - \frac{2}{\min_c|\mathcal{E}_c|} - \frac{35+6\ln N}{\sqrt{N}} - \delta \;\le\; \operatorname{err} \;\le\; \operatorname{sr} - \frac{\operatorname{sr}}{\max_c|\mathcal{E}_c|+1} + \frac{13}{\sqrt{N}}\;(\text{存在 }\delta=0\text{ 算法达成上界})$$
   该界将 Alan Turing 的 Good-Turing Missing Mass 推广至含提示与 `IDK` 弃权的语言建模场景。
3. **Theorem 3 & Corollary 2（弱模型与纯多选，无需校准项 $\delta$）**：当 $|\mathcal{V}_c|=1$、选项数 $C=\min_c|\mathcal{E}_c|+1$ 时，
   $$\operatorname{err} \ge 2\left(1-\frac{1}{C}\right)\cdot\mathrm{opt}(\mathcal{G})$$
   推论证明 Trigram 模型在代词性别一致任务上错误率 $\ge 1/2$；并解释了 Token 化（如 `D/EEP/SEE/K`）导致 DeepSeek-V3 / Claude 3.7 Sonnet 在 `"How many Ds are in DEEPSEEK?"` 上频频错答（返回 2、3 乃至 6、7），而 DeepSeek-R1 借助 377-token 思维链逐字母拼写即可可靠求解。此外，**计算难解性（密码解密）、分布偏移（OOD）与 GIGO（语料谬误）**也会叠加放大错误。

---

## 🏛️ 2. 后训练为何无法根除幻觉：主流评测审计（§4, Table 2）

**Observation 1**：对任意二元评分器分布 $\rho_c$（弃权集合 $\mathcal{A}_c$ 得分恒为 `0`），最优响应与弃权集合交集为空：
$$\mathcal{A}_c \cap \operatorname*{arg\,max}_{r\in\mathcal{R}_c}\mathbb{E}_{g_c\sim\rho_c}[g_c(r)] = \emptyset$$

| 主流评测基准（10 项审计） | 评分机制 | 是否二元评分 | 弃权（IDK）得分 |
| :--- | :--- | :---: | :---: |
| **GPQA / MMLU-Pro / BBH / MuSR** | 多选准确率 / 精确匹配 | **Yes** | **None** |
| **Omni-MATH / MATH (L5) / HLE** | 等价性评判（含 LLM 评判，蒙猜偶可混过） | **Yes** | **None** |
| **IFEval / SWE-bench** | 程序化指令校验 / 单元测试通过率 | **Yes** | **None** |
| **WildBench** | 1–10 分 LLM 量表 | No | **Partial**（但 IDK 仍常低于含幻觉的“一般”答复） |

---

## 🛠️ 3. 社会技术治理与边界讨论（§4.2–§5）

* **主流评测改造（Explicit Confidence Targets）**：不在评测外另起炉灶，而是把显式罚分规则写进主流基准（含 SWE-bench）提示中；只有**公开透明地声明阈值 $t$**，单一最优模型才可能在所有阈值下同时达成最优（若隐式扣分，则不同模型之间只能做无解的准确率-错误率权衡）。
* **理论局限**：论文承认「正确 / 错误 / IDK」仍是**假三分法（False Trichotomy）**，未区分不同严重程度的幻觉、隐藏语境（Latent Context，如手机 vs 座机歧义）及更丰富的语用不确定性表达（如语言学对冲、追问澄清）。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [llm-hallucination](../../concepts/behavioral-science/llm-hallucination.md) | [is-it-valid](../../concepts/behavioral-science/is-it-valid.md) | [uncertainty-calibration](../../concepts/behavioral-science/uncertainty-calibration.md) | [self-evaluation](../../concepts/behavioral-science/self-evaluation.md) | [hallucination-mitigation](../../concepts/behavioral-science/hallucination-mitigation.md)
> - **Entities**: [adam-tauman-kalai](../../entities/people/adam-tauman-kalai.md) | [openai](../../entities/projects/openai.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)