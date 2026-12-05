---
title: "Siren’s Song in the AI Ocean: A Survey on Hallucination in Large Language Models"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/2023/09/03/sirens-song-llm-hallucination-survey.md"
author: "Yue Zhang, Yafu Li, [[leyang-cui]], Deng Cai, Lemao Liu, et al."
published: 2023-09-03
updated_at: "2026-12-05"
tags:
  - "llm-hallucination"
  - "survey"
  - "eval-benchmarks"
  - "mitigation-strategies"
---

# Siren’s Song in the AI Ocean: A Survey on Hallucination in Large Language Models

> [!NOTE]
> 本 L2 Summary 重编自 **[tencent-ai-lab](../../entities/projects/tencent-ai-lab.md)** 等机构（一作 Yue Zhang、通讯 **[leyang-cui](../../entities/people/leyang-cui.md)** 等 16 位作者）的 LLM 幻觉全景综述（`arXiv:2309.01219v3`，含 2024–2025 修订）。论文重构了适配通用大模型的三元幻觉分类法（输入冲突 / 上下文冲突 / 事实冲突），系统梳理了预训练、对齐与推理全生命周期根因、14 个主流评测基准（Table 3/6）以及数据/对齐/解码/外挂知识四大治理谱系 [source: sirens-song-llm-hallucination-survey | as-of: 2023-09-03]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（SFT 行为克隆致幻律 / Capability Misalignment）**：在 SFT 阶段喂入超出基座模型预训练参数边界的新知识指令，不会教模型“诚实”，反而通过行为克隆强迫模型用肯定语气编造未知答案，反而推高推理期幻觉率（§4, §5.2.2; Schulman, Gekhman et al. 2024）。
* **Atom 2（诚实导向 RL 优于诚实导向 SFT，但面临过度保守权衡）**：人工编写的拒答 SFT 样本只反映标注者而非模型自身知识边界且 OOD 泛化差；非对称奖惩 RL（Table 9：无保留正确 `+1`、无保留错误 `-4`、拒答 `0`）能让 LLM 自主探明自身边界，但若有用性与诚实性奖励失衡会退化为**过度保守（over-conservatism）**（Table 10）。
* **Atom 3（表征-生成解耦：隐藏态往往“知道真伪”，解码阶段失真）**：隐藏层线性探针（SAPLMA）与注意力头干预（ITI）证明相当比例的事实幻觉并非底层表征缺失，而是由采样随机性（top-p/top-k）、局部-全局优化错配与**幻觉滚雪球效应（Hallucination Snowballing）**导致表层输出背离内部真值（§4.4, §5.4.1, §5.4.6）。
* **Atom 4（外挂 RAG 的“参数-上下文冲突”衰减律）**：当检索证据与参数记忆冲突或位于长上下文中部（[lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md)）时，标准解码仍偏向参数幻觉；需借助对比解码（如 CAD 对比有无上下文的概率分布）或人机查询对齐（MixAlign）强制拉高上下文忠实度（§5.4.1–5.4.2, §5.5）。
* **Atom 5（跨语言幻觉不对称 & 推理模型校准优势）**：同一模型对同一事实呈现显著跨语言幻觉断层（如英文准确答出 2020 年丹佛人口 `715,522`，中文提问或作答即幻觉为 `73,921` / `704,621`，Table 12）；而具备自我反思（"wait, but"）的大推理模型配合校准奖励 RL，可显著改善能力边界感知（§6）。

---

## 🧭 1. 三元幻觉分类法与非幻觉边界（§2, Table 1–2）

相较传统单任务 NLG 仅聚焦“忠实于源文本”，通用 LLM 因万亿级含噪网文预训练、多任务自由生成及高风险领域（医疗/法律）错误隐蔽性，需划分为三类：
1. **Input-conflicting（输入冲突）**：偏离用户指令意图或源文本内容（如摘要把人名 "Hill" 改成 "Lucas"，或长文问答凭空编造未提及的寺庙 *"Eihei-ji in Japan"*）。
2. **Context-conflicting（上下文冲突）**：长输出/多轮对话中自相矛盾（受限于长程记忆与 [lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md)）。
3. **Fact-conflicting（事实冲突）**：违背既定世界知识**或无法被世界知识验证**（作者为可操作性将一切不可验证陈述归入此类，但指出其未必总有害，如启发式科研构想）。

* **明确排除的四类相邻问题（Table 2）**：**Ambiguity（歧义）**、**Incompleteness（不完整）**、**Bias（社会偏见）** 与 **Under-informativeness（过度保守/回避可答问题）**。

---

## 🔍 2. 全生命周期四大根因（§4）

| 阶段 | 核心机理与代表实证 |
| :--- | :--- |
| **1. 预训练知识缺口** | 虚假共现关联（spurious correlations）、过时/偏见/伪造网页语料被复制放大、中长尾实体事实严重掉点（`Head-to-Tail`）、知识召回与多跳推理不足 |
| **2. 能力边界高估** | 大模型在正误答案上的分布熵过于接近（Kadavath et al.）、对不可答问题识别远逊人类（含 GPT-4）、口头置信度系统性过自信 |
| **3. 对齐引入失真** | SFT 能力错配/行为克隆迫使编造；RLHF 奉承（**Sycophancy**）令模型迎合用户错误前提；奖励失衡导致过度拒答 |
| **4. 推理与解码动态** | top-p/top-k 采样随机性推高幻觉（多项事实基准上贪心解码优于采样）；**幻觉滚雪球**（为维持自洽顺着早期错误越编越远）；局部下一步最优不保证全局事实有效；RAG 期参数-上下文冲突与网络合成语料污染 |

---

## 📊 3. 评测基准、检测范式与治理全景（§3, §5, Table 3/6/11）

* **代表基准与模型实测（Table 3 & Table 6）**：
  * 生成式：`TruthfulQA`（817）、`FactualityPrompt`（16,000）、`FActScore`（500，原子事实拆解精度）、`SAFE`（2,280，多步 Google 搜索验证）、`SimpleQA`（4,326，无歧义事实）；
  * 判别式：`HaluEval`（35,000）、`HaluEval 2.0`（11,770）、`FACTOR`（4,030）、`HalluQA`（450，中文）、`FELM`（847）、`Lynx`（15,000）、`FactCHD`（58,343）；
  * **Table 6 典型得分**：`gpt-4o`（HaluEval `87.9%` / SimpleQA `38.8`）、`Claude 3.5 Sonnet`（`84.5%` / `28.9`）、`gpt-4-turbo`（`86.0%` / `24.2` / TruthfulQA `59.0%`）、`Llama 3.1 70B`（HaluEval `87.0%`）、`GPT-3.5-Turbo`（HaluEval `62.2%`）。
* **四大治理矩阵（§5）**：
  1. **数据与预训练（§5.1）**：参考语料相似度过滤（GPT-3）、启发式清洗（Falcon `RefinedWeb`）、教科书级高质量合成数据（`phi-1.5`）、高可信源上采样（Llama 2 维基百科）、句首追加主题前缀（Topic-prefix）。
  2. **对齐与编辑（§5.2–5.3, §5.5）**：少而精专家 SFT（LIMA 1k vs 含大量幻觉的 Alpaca 52k）、自动 SFT 过滤（AlpaGasus/Platypus）、表征对比训练（TruthX）、RLHF 与过程监督（GPT-4 合成幻觉 RM+RL 使 TruthfulQA 从 `~30% → ~60%`）、诚实导向非对称 RL、模型编辑（SERAC/ROME/MEMIT）。
  3. **解码与检测（§5.4.1, §5.4.3–5.4.6）**：Factual-nucleus 采样、**CoVe**（验证链）、**ITI**（注意力头真值方向干预）、**CAD**（上下文对比解码）、**DoLa**（跨层对比解码）；黑盒一致性检测 **SelfCheckGPT**、多智能体辩论与 `LM vs LM` 交叉质询、隐藏态探针 **SAPLMA**。
  4. **外部知识与后验修正（§5.4.2, Table 11）**：生成期检索（WebGPT、Adaptive-Retrieval、ReAct、RETRO、Chain-of-Knowledge、REPLUG）+ 后验查证改写（**RARR**、Verify-then-Edit、LLM-Augmenter、CRITIC、FacTool、PURR）+ 人机对齐 **MixAlign**。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [llm-hallucination](../../concepts/behavioral-science/llm-hallucination.md) | [hallucination-mitigation](../../concepts/behavioral-science/hallucination-mitigation.md) | [self-evaluation](../../concepts/behavioral-science/self-evaluation.md) | [retrieval-augmented-generation](../../concepts/behavioral-science/retrieval-augmented-generation.md) | [lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md)
> - **Entities**: [leyang-cui](../../entities/people/leyang-cui.md) | [tencent-ai-lab](../../entities/projects/tencent-ai-lab.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)