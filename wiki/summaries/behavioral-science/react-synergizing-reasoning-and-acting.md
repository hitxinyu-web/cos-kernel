---
title: "ReAct: Synergizing Reasoning and Acting in Language Models"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/2022/10/06/react-synergizing-reasoning-and-acting.md"
author: "[[shunyu-yao]], Jeffrey Zhao, Dian Yu, Nan Du, Izhak Shafran, [[karthik-narasimhan]], Yuan Cao"
published: 2022-10-06
updated_at: "2026-12-05"
tags:
  - "react"
  - "llm-agents"
  - "chain-of-thought"
  - "interactive-decision-making"
---

# ReAct: Synergizing Reasoning and Acting in Language Models

> [!ABSTRACT]
> 本 L2 Summary 重编自 Princeton & Google 经典论文（`arXiv:2210.03629`）。论文提出 **[ReAct](../../concepts/behavioral-science/react-agent-architecture.md)** 范式，将语言智能体的动作空间扩展为环境动作与自由语言思考的并集 $\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$，通过交错生成 **[推理轨迹](../../concepts/behavioral-science/reasoning-trace.md)** 与 **[环境动作](../../concepts/behavioral-science/action-generation.md)** 实现“以思促行（Reason to Act）”与“以行校思（Act to Reason）”的协同闭环，在 HotpotQA、FEVER、ALFWorld 与 WebShop 四类基准上显著提升事实忠实度、长程决策成功率与人工可干预性 [source: react-synergizing-reasoning-and-acting | as-of: 2022-10-06]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（事实忠实度 vs. 推理灵活性的结构性权衡）**：在 HotpotQA 人工抽检（200 条轨迹）中，ReAct 将失败案例中的**幻觉占比从 CoT 的 `56%` 压至 `0%`**（假阳性从 `14%` 降至 `6%`），但交错结构约束使其**推理错误占比升至 `47%`**（CoT 仅 `16%`，典型模式为重复陷入相同思考-检索死循环），另有 **`23%`** 源于检索返回无信息内容后难以恢复。
* **Atom 2（内外知识混合路由实现帕累托最优）**：单一范式均非最优；用极简启发式组合 `ReAct → CoT-SC`（HotpotQA 7 步 / FEVER 5 步未解则退回 CoT-SC）或 `CoT-SC → ReAct`（多数投票占比 $<50\%$ 时调用 ReAct 查证），仅用 **3–5 次采样**即可达到纯 CoT-SC **21 次采样**的水平并全面超越单一基线。
* **Atom 3（稀疏高层目标思考远胜密集环境状态复述）**：在 ALFWorld 上，允许模型稀疏自主分解子目标与常识定位的 ReAct（`71%`）大幅击败仅复述环境反馈的 Inner Monologue 风格消融 `ReAct-IM`（`53%`），也大幅超越训练于 $10^5$ 专家轨迹的模仿学习 BUTLER（`37%`）。
* **Atom 4（微调 ReAct 学的是“通用求知技能”，微调 CoT/Standard 学的是“死记硬背”）**：仅用 `3,000` 条自举正确轨迹微调小模型，PaLM-8B 微调 ReAct 击败所有 PaLM-62B 提示法，PaLM-62B 微调 ReAct 击败所有 PaLM-540B 提示法（且训练 `4,000` 步仍持续收益），而 Standard/CoT 微调在 `1,000–2,000` 步后即过拟合退化。
* **Atom 5（语言思考空间提供低成本“人在回路”策略编辑接口）**：人类只需修改轨迹中 **2 处错误思考**（如 Appendix A.3 中删除 Act 17 幻觉并修正 Act 23 提示），即可在线纠偏后续整条行动策略，无需改权重或手工键入数十步动作。

---

## 🏗️ 1. 机制与任务适配

* **扩展动作空间**：$\hat{\mathcal{A}} = \mathcal{A} \cup \mathcal{L}$。思考 $\hat{a}_t \in \mathcal{L}$ 不改变外部环境，仅将推理结论追加至上下文 $c_{t+1}=(c_t,\hat{a}_t)$，承担目标分解、常识注入、观察提纯、子目标追踪与异常处理。
* **密疏自适应节奏**：知识密集型推理（HotpotQA 6-shot / FEVER 3-shot，配极简 Wikipedia API：`search[entity]`、`lookup[string]`、`finish[answer]`）采用**密集交替**（Thought–Action–Obs）；长程交互决策（ALFWorld 2-shot / WebShop 1-shot）采用**稀疏异步**，由 LLM 自主决定何时思考。

---

## 📊 2. 四大基准核心定量结果

### 知识密集型推理（PaLM-540B 与 GPT-3 `text-davinci-002`）
* **HotpotQA / FEVER（PaLM-540B）**：FEVER 上 ReAct（`60.9`）显著优于 CoT（`56.3`）；HotpotQA 上单 ReAct（`27.4`）略低于 CoT（`29.4`），但在 500 题验证子集上 GPT-3 达 `30.8`（PaLM-540B `29.4`）。最优策略分别为 `ReAct → CoT-SC`（HotpotQA）与 `CoT-SC → ReAct`（FEVER）。
* **HotpotQA 200 样本人工归因（Table 2）**：

| 类别 | 模式 | ReAct | CoT |
| :--- | :--- | :---: | :---: |
| **Success** | True positive（推理与事实均对） | **`94%`** | `86%` |
| **Success** | False positive（答对但推理/事实幻觉） | **`6%`** | `14%` |
| **Failure** | Hallucination（事实/推理幻觉） | **`0%`** | `56%` |
| **Failure** | Reasoning error（含死循环未跳出） | `47%` | `16%` |
| **Failure** | Search result error（检索无有效信息） | `23%` | `-` |
| **Failure** | Label ambiguity（答案正确但标签不精确/过时） | `29%` | `28%` |

### 交互式长程决策（Table 3 & Table 4）

| Benchmark | 核心基线对比 | ReAct 表现 | 关键发现 |
| :--- | :--- | :--- | :--- |
| **ALFWorld**（134 未见游戏，6 类任务） | Act best `45%` · ReAct-IM best `53%` (`48%` avg) · BUTLER ($10^5$ 轨迹) `37%` | **PaLM-540B `71%` best (`57%` avg)** · **GPT-3 `78.4%`** | 即使最差一次试验（`48%`）也击败 Act 与 BUTLER 最佳结果；相对 Act 提升 `33%–90%`（均值 `+62%`），绝对超越 BUTLER **`+34%`** |
| **WebShop**（500 测试指令，118 万商品） | Act `62.3 / 30.1%` · IL `59.9 / 29.1%` · IL+RL `62.4 / 28.7%` · Human Expert `82.1 / 59.6%` | **Score `66.6` / SR `40.0%`** | 仅 1-shot 提示即绝对超越 IL/IL+RL 最佳成功率 **`+10%`**，但距人类专家（更强的多轮探索与改写查询）仍有明显差距 |

---

## ⚠️ 3. 局限与实务边界

* **上下文长度瓶颈**：复杂动作空间需要更多轨迹示例，极易超出 in-context learning 长度限制；
* **非信息检索脱轨与死循环**：一旦检索返回空/噪声（`23%`），纯提示 ReAct 缺乏显式跳出机制；
* **过时标签纠偏（Appendix A.2）**：真实联网交互使 ReAct 能拿到比静态数据集更新的事实（如酒店扩建后的真实客房数），但也暴露了离线基准评测的时效滞后问题。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [react-agent-architecture](../../concepts/behavioral-science/react-agent-architecture.md) | [reasoning-trace](../../concepts/behavioral-science/reasoning-trace.md) | [action-generation](../../concepts/behavioral-science/action-generation.md) | [chain-of-thought-prompting](../../concepts/behavioral-science/chain-of-thought-prompting.md) | [inferential-reasoning](../../concepts/philosophy-epistemology/inferential-reasoning.md) | [interleaved-interaction-policy](../../concepts/philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [google](../../entities/projects/google.md) | [shunyu-yao](../../entities/people/shunyu-yao.md) | [karthik-narasimhan](../../entities/people/karthik-narasimhan.md) | [neurips](../../entities/projects/neurips.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)