---
title: "Loop Engineering: Getting Started with Loops"
type: "summary"
tier: "L2"
origin: "ingest | raw/articles/2026/06/30/loop-engineering-getting-started-with-loops.md"
author: "[[delba-de-oliveira]], [[michael-segner]]"
published: 2026-06-30
updated_at: "2026-12-05"
tags:
  - "loop-engineering"
  - "agentic-loops"
  - "claude-code"
  - "software-engineering-agents"
---

# Loop Engineering: Getting Started with Loops

> [!ABSTRACT]
> 本 L2 Summary 重编自 **[anthropic](../../entities/projects/anthropic.md)** **[claude-code](../../entities/projects/claude-code.md)** 团队（**[delba-de-oliveira](../../entities/people/delba-de-oliveira.md)**、**[michael-segner](../../entities/people/michael-segner.md)**）的 **[loop-engineering](../../concepts/behavioral-science/loop-engineering.md)** 入门指南。文章将“循环”定义为**智能体在满足停止条件前持续重复工作周期**，按人类交接的职责（校验 / 停止条件 / 触发器 / 完整提示）划分四类循环，并给出代码质量保障与 Token 成本控管的实务法则 [source: loop-engineering-getting-started-with-loops | as-of: 2026-06-30]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（四类循环的本质是人类逐步让渡四层控制权）**：从 [turn-based-loop](../../concepts/behavioral-science/turn-based-loop.md)（让渡**校验**，用 `SKILL.md`）→ [goal-based-loop](../../concepts/behavioral-science/goal-based-loop.md)（让渡**停止条件**，用 `/goal` 独立评估器防过早收工）→ [time-based-loop](../../concepts/behavioral-science/time-based-loop.md)（让渡**触发时机**，用本地 `/loop` 或云端 `/schedule`）→ [proactive-loop](../../concepts/behavioral-science/proactive-loop.md)（让渡**完整提示**，组合 `/schedule` + `/goal` + Skills + Dynamic Workflows + Auto Mode 实现无人值守流式处理）。
* **Atom 2（定量可验证标准 + 独立评估器是 `/goal` 有效的核心前提）**：只有给出确定性退出条件（如测试全过、Lighthouse $\ge 90$）与显式次数上限（如 `stop after 5 tries`），评估器才能在主模型想过早停手时把它打回继续迭代。
* **Atom 3（能用确定性脚本做的事，绝不让 LLM 每轮重新推理）**：把确定性步骤封装进随 Skill 附带的脚本（如 PDF 填表脚本），比让 Agent 每轮推理重写更省 Token 且更稳定；同时在启动大规模动态工作流前必须**先小切片 Pilot 测算 Token 消耗**。
* **Atom 4（用干净上下文的第二 Agent 做对抗审查，并把单次纠偏沉淀为系统规则）**：主 Agent 存在自身推理惯性偏差，需用全新上下文的第二 Agent（如 `/code-review` 或并行 worktree + 对抗裁判）审查；每次发现不达标时，不能只修个案，要编码回 `SKILL.md` 改进所有未来轮次。
* **Atom 5（模型档位、Effort 与定时频率是循环成本的三大杠杆）**：日常例行扫描路由给更小更快模型、仅把高阶判断留给强模型；`/loop` 频率须匹配外部状态实际变化频率，并用 `/usage`、`/goal`、`/workflows` 实时监控与止损。

---

## 🧭 1. 四类智能体循环选型矩阵

| 循环类型 | 人类交出什么 | 触发器 | 停止条件 | 最佳适用场景 | 核心原语 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **[Turn-based](../../concepts/behavioral-science/turn-based-loop.md)** | 校验步骤（Check） | 用户提示 | 模型/用户判定完成 | 探索性、非例行短任务 | 自定义验证 `SKILL.md`（如 Chrome DevTools MCP 端到端 UI 自测） |
| **[Goal-based](../../concepts/behavioral-science/goal-based-loop.md)** | 停止条件（Stop） | 实时手动提示 | 达标（评估器检查）或达轮次上限 | 有确定性指标的迭代任务 | `/goal` + 显式轮次上限 |
| **[Time-based](../../concepts/behavioral-science/time-based-loop.md)** | 触发器（Trigger） | 固定时间间隔 | 手动取消或事件完结（PR 合并/队列空） | 周期汇总或轮询外部系统（CI/PR 评审） | `/loop`（本机关机即停）、`/schedule`（云端例行） |
| **[Proactive](../../concepts/behavioral-science/proactive-loop.md)** | 完整提示（Prompt） | 事件或定时（无实时人工） | 单个任务达标；例程常驻至关闭 | 稳定重复的任务流（Bug 分诊、迁移、依赖升级） | `/schedule` + `/goal` + Skills + Dynamic Workflows + Auto Mode |

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [loop-engineering](../../concepts/behavioral-science/loop-engineering.md) | [turn-based-loop](../../concepts/behavioral-science/turn-based-loop.md) | [goal-based-loop](../../concepts/behavioral-science/goal-based-loop.md) | [time-based-loop](../../concepts/behavioral-science/time-based-loop.md) | [proactive-loop](../../concepts/behavioral-science/proactive-loop.md) | [interleaved-interaction-policy](../../concepts/philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [delba-de-oliveira](../../entities/people/delba-de-oliveira.md) | [michael-segner](../../entities/people/michael-segner.md) | [anthropic](../../entities/projects/anthropic.md) | [claude-code](../../entities/projects/claude-code.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)