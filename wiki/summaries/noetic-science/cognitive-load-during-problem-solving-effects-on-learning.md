---
title: "Cognitive Load During Problem Solving: Effects on Learning"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/1988/04/01/cognitive-load-during-problem-solving-effects-on-learning.md"
author: "[[john-sweller]]"
published: 1988-04-01
updated_at: "2026-12-05"
tags:
  - "cognitive-load-theory"
  - "means-ends-analysis"
  - "schema-acquisition"
  - "nonspecific-goal-strategy"
---
# L2 Summary | Cognitive Load During Problem Solving: Effects on Learning (1988)

## 📖 学术源流与元数据
- **原始信源**: `cognitive-load-during-problem-solving-effects-on-learning.md`（*Cognitive Science*, 1988, 12(2), 257–285；新南威尔士大学教育学院 [john-sweller](../../entities/people/john-sweller.md)，计算模型于匹兹堡大学 LRDC 访问期间完成）
- **历史注记**：原文系统阐述“认知负荷（cognitive load）”与加工容量约束，尚未提出后来的“内在/外在/相关”三元负荷分类，亦未把“规则自动化”作为独立学习机制展开；文中并直接挑战“通过常规解题即自动学习”的架构假设（如 Anderson 1982；SOAR / Laird, Newell, & Rosenbloom 1987）。

## 🎯 核心学术宗旨
质疑传统教学与发现学习（如 Bruner 1961）“大量做常规限定目标习题即可自然学会领域知识”的假设。[john-sweller](../../entities/people/john-sweller.md) 结合 PRISM 最小产生式系统建模与高中生双任务三角学实验，论证新手惯用的 **[means-ends-analysis](../../concepts/noetic-science/means-ends-analysis.md)（手段-目的分析）** 虽能有效达成解题目标，却因高控制复杂度与注意力窄化严重挤占 **[schema-acquisition](../../concepts/noetic-science/schema-acquisition.md)（图式习得）** 所需认知资源；改用 **[nonspecific-goal-strategy](../../concepts/noetic-science/nonspecific-goal-strategy.md)（无特定目标前向策略）** 可在有限状态空间内释放认知容量，显著提升问题结构表征编码。

---

## ⚛️ 核心预测原子（Predictive Atoms）

1. **目标达成与图式习得的机制解耦（手段-目的干扰律）**：新手在缺乏领域图式（识别问题状态类别及对应操作的知识结构）时采用 [means-ends-analysis](../../concepts/noetic-science/means-ends-analysis.md)，须同时在有限容量中维护当前状态、目标状态、状态-目标差异、算子关系及子目标栈；在容量固定且解题与学习机制分立的前提下，高搜索负荷将直接挤占图式习得所需资源，并使选择性注意力聚焦于“当前与目标的差异”而非“既往状态与操作的映射”。
2. **最小产生式系统先验负荷差（控制复杂度优于存储量度量）**：在初始工作记忆完全一致（`14` 条陈述）的 3 步运动学方程链问题中，PRISM 最小模型显示手段-目的分析在所有指标上均高于无特定目标前向搜索（概念产生式 `4 vs 1`、PRISM 实际实现 `10 vs 2`、周期 `5 vs 3`、条件匹配总数 `29 vs 17`、工作记忆均值 `15.5 vs 14.0`、峰值 `16.0 vs 14.0`）；即便用纸笔卸载子目标使存储量不再构成瓶颈，每步在“直接求解/子目标求解/深度建链/广度建链”间反复决策的控制开销依然不可消除。
3. **双任务容量重分配与结构特征选择性编码律**：在 24 名十年级学生（$n=12$ 常规组 vs. $n=12$ 无特定目标组）的 6 题两步三角学双任务实验中，主任务总解题耗时（$F(1,22)=.17$）与数学错误率（$F=0$）无显著组间差（但无目标组 6 题全部略快，$p=.016$），原因是被试将释放的剩余容量自主分配给了次任务（复现前一题的初始已知条件与解）；结果无目标组在**全部 3 项图式相关结构特征**（角位置、边位置、解步骤）及**边数值**上显著少错，而对表层无关细节（线段标签、角数值）无显著差异。
4. **前向策略三分与有限状态空间适用边界**：Sweller 严格区分三类前向工作策略——专家的图式驱动前向求解、手段-目的在局部的缩差前向步、以及新手无图式的自由前向搜索；后者**仅适用于状态空间受限的领域**（通常不超过约 12 个未知数且算子更少的中学数学、运动学、几何与三角学），在包含数千条路径的庞大状态空间中无目标自由搜索将彻底失效。
5. **教学操练替代律（无目标题与样例优先，常规题留作测验）**：在以图式习得为核心的初学阶段，应以**无特定目标问题**或**样例（worked examples，Sweller & Cooper 1985）**替代海量常规限定目标习题操练；常规问题虽因长期投入仍能产生一定学习，但效率低下，更宜保留用于**学业测验或（可能的）动机激励工具**。*(注：原文从未推荐“引导式发现 / guided discovery”。)*

---

## 📊 核心仿真与双任务实证数据

### 1. PRISM 最小产生式仿真（3 步运动学方程链：$s=vt,\; v=.5V,\; V=at$，原文 Table 1 & 2）
| 复杂度指标 | 常规手段-目的（Means-Ends） | 无特定目标（Non-Specific Goal） |
| :--- | :---: | :---: |
| 初始工作记忆陈述数 | `14` | `14` |
| **平均工作记忆陈述数** | **`15.5`** | **`14.0`** |
| **峰值工作记忆陈述数** | **`16.0`** | **`14.0`** |
| **活跃产生式数（概念 / PRISM 实现）** | **`4`** *(代码 10 条)* | **`1`** *(代码 2 条)* |
| **运行周期数（Cycles）** | **`5`**（2 步回溯 + 3 步前推） | **`3`**（纯前推） |
| **条件匹配总数** | **`29`** | **`17`** |

### 2. 双任务三角学实验（$N=24$，十年级，15–16 岁，6 题两步三角方程，仅写方程不求数值）
- **精确实验操控**：无特定目标组被告知“尽可能多求边长”，且**明确标出与常规题无关的 2 条边无需计算**，确保两组求解完全相同的 2 条目标边；每题限时 5 分钟（300 秒），完成第 $k$ 题（$k=2\dots 6$）后立即默写复现第 $k-1$ 题的原图已知条件与正解（共 5 次复现）。
- **既往对照参考**：文中综述 Owen & Sweller（1985）无次任务三角学实验显示，时间匹配下常规组每计算一条边的数学错误率是无目标组的 **4–6 倍**。
- **1988 次任务复现错误均值（0–5 分，Mann-Whitney $U(12,12)$，$\alpha=.05$，原文 Table 6）**：

| 复现错误维度 | Sweller 原文图式相关性归类 | 常规组均值 | 无特定目标组均值 | Mann-Whitney $U$ | 显著性 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Angle-position（角位置）** | **图式相关** | `2.4` | `1.1` | `29` | **显著** |
| **Side-position（边位置）** | **图式相关** | `1.6` | `1.2` | `41` | **显著** |
| **Solution（解题步骤）** | **图式相关** | `3.4` | `1.5` | `17.5` | **显著** |
| **Side-value（边数值）** | 预设图式无关 *(唯一例外显著)* | `2.6` | `1.3` | `27` | **显著** |
| Segment-labels（线段标签） | 预设图式无关 | `2.9` | `2.4` | `55` | 不显著 |
| Angle-value（角数值） | 预设图式无关 | `3.6` | `3.4` | `63` | 不显著 |

---

## ⚠️ 原文明确声明的局限与边界
1. **记忆复现只是图式习得的必要前提而非充分定义**：作者明言图式远不止对已知条件与解的记忆，但二者构成构建图式的前提。
2. **1988 实验未测迁移表现**：本实验专为检验搜索负荷是否释放结构编码容量而设，未像 1983/1985 研究那样测试对后续新题的迁移。
3. **仿真未显式建模学习且不能解联立方程**：最小模型仅测算相对搜索负荷（依赖“固定容量+机制分立”三前提逻辑推演干扰），且 4 条手段-目的规则无法直接求解联立方程组。
4. **缺乏先验物理负荷指标**：尚无同时计入题目难度、知识储备与策略的直接负荷测量器，作者将最小计算模型作为试探性先验标尺提出。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [john-sweller](../../entities/people/john-sweller.md) | [cognitive-science](../../entities/projects/cognitive-science.md)
> - **Concepts**: [cognitive-load-theory](../../concepts/noetic-science/cognitive-load-theory.md) | [means-ends-analysis](../../concepts/noetic-science/means-ends-analysis.md) | [schema-acquisition](../../concepts/noetic-science/schema-acquisition.md) | [nonspecific-goal-strategy](../../concepts/noetic-science/nonspecific-goal-strategy.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L3 Syntheses**: [dynamic-cognitive-scaffolding](../../syntheses/noetic-science/dynamic-cognitive-scaffolding.md)