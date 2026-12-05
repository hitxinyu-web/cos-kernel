---
title: "Agent Fundamentals Training (60–90 min)"
type: "synthesis"
tier: "L3"
origin: "dream | wiki-visual | 2026-07-19"
updated_at: "2026-12-05"
tags:
  - agentic-systems
  - training
  - neural-artifacts
  - behavioral-science
---

# Agent 基础培训 · 不变原理（60–90 分钟）

> [!VISUAL] 🌐 [Interactive Deck: Agent Fundamentals Training](../../../visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html)

> [!ABSTRACT]
> 基于 Phase 2 重编校准后的 8 篇 AI Agent 核心支柱 L2 提炼的 **原则层** 培训大纲：Token & Transformer 注意力预算 → Context Rot & Lost-in-the-Middle → Context Engineering → ReAct & Loop Engineering → Agent Harness → 幻觉统计定理与验证门。厂商型号参数与逆向阈值降级为案例层脚注，不进核心考纲。

## 🎯 Learning Outcomes

学员结束时应能：

1. 说明一次 Agent 回合中 token 的流向与 Transformer 复杂度权衡（$O(n^2 d)$ 序列注意力预算 vs. 常数路径长度 $O(1)$，[attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md)）。
2. 解释为何“能装下”不等于“能用好”（[attention-budget](../../concepts/behavioral-science/attention-budget.md)、[context-rot](../../concepts/behavioral-science/context-rot.md) 与 300-KV 对中段暴跌至 45.6% 的 [lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md)，[lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)）。
3. 画出 ReAct `Thought → Action → Observation` 闭环（及纯 CoT 56% 幻觉 vs. ReAct 0% 幻觉对照，[react-synergizing-reasoning-and-acting](../../summaries/behavioral-science/react-synergizing-reasoning-and-acting.md)），并按任务选择 loop 类型与停止条件（[loop-engineering-getting-started-with-loops](../../summaries/behavioral-science/loop-engineering-getting-started-with-loops.md)）。
4. 给出至少两个 [context-engineering](../../concepts/behavioral-science/context-engineering.md) 动作（高海拔提示、混合渐进披露、压缩与笔记，[effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md)）与一种 [agent-harness](../../concepts/behavioral-science/agent-harness.md) 分工模式（生成-评估解耦 + Scaffolding Scarcity 减法原则，[harness-design-long-running-apps](../../summaries/behavioral-science/harness-design-long-running-apps.md)）。
5. 理解幻觉的统计学根源（singleton rate Good-Turing 下界 + 9/10 主流基准二元计分惩罚弃答，[why-language-models-hallucinate](../../summaries/behavioral-science/why-language-models-hallucinate.md)；三类幻觉谱系与四阶段成因，[sirens-song-llm-hallucination-survey](../../summaries/behavioral-science/sirens-song-llm-hallucination-survey.md)），把测试/引用/显式置信度拒答作为内生闭环部件。

## 🗺️ Deck Map & Chapters (12 slides)

| # | Slide | Chapter / Theme | Primary nodes |
|---|---|---|---|
| 00 | Cover | — | — |
| 01 | Roadmap / 课程地图 | — | 本页 |
| 02 | Tokens | **Ch1: Token 与注意力计算** | [tokens](../../concepts/behavioral-science/tokens.md) · [tokenization](../../concepts/behavioral-science/tokenization.md) · [tiktoken](../../concepts/behavioral-science/tiktoken.md) |
| 03 | Attention budget | **Ch1: Token 与注意力计算** | [attention-budget](../../concepts/behavioral-science/attention-budget.md) · [context-rot](../../concepts/behavioral-science/context-rot.md) · [kv-cache](../../concepts/behavioral-science/kv-cache.md) |
| 04 | Lost-in-the-middle | **Ch2: 长上下文与检索性能** | [lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md) · [u-shaped-performance-curve](../../concepts/behavioral-science/u-shaped-performance-curve.md) |
| 05 | Context engineering | **Ch2: 长上下文与检索性能** | [context-engineering](../../concepts/behavioral-science/context-engineering.md) · [compaction](../../concepts/behavioral-science/compaction.md) · [structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md) |
| 06 | Chapter 3 Overview | **Ch3: 循环工程与 Harness 架构** | [loop-engineering](../../concepts/behavioral-science/loop-engineering.md) |
| 07 | ReAct | **Ch3: 循环工程与 Harness 架构** | [react-agent-architecture](../../concepts/behavioral-science/react-agent-architecture.md) · [reasoning-trace](../../concepts/behavioral-science/reasoning-trace.md) · [action-generation](../../concepts/behavioral-science/action-generation.md) |
| 08 | Loop engineering | **Ch3: 循环工程与 Harness 架构** | [loop-engineering](../../concepts/behavioral-science/loop-engineering.md) · [goal-based-loop](../../concepts/behavioral-science/goal-based-loop.md) |
| 09 | Harness | **Ch3: 循环工程与 Harness 架构** | [agent-harness](../../concepts/behavioral-science/agent-harness.md) · [self-evaluation](../../concepts/behavioral-science/self-evaluation.md) |
| 10 | Hallucination | **Ch4: 幻觉定理与不确定校准** | [llm-hallucination](../../concepts/behavioral-science/llm-hallucination.md) · [is-it-valid](../../concepts/behavioral-science/is-it-valid.md) |
| 11 | Invariant checklist & References | **End: 结业清单与信源** | 本页 |

## ⏱️ Timing & Pedagogical Design

| Mode | Duration | Cuts |
|---|---|---|
| Compact | ~60 min | 缩短 04 / 08 沙盘，checklist 口头勾选 |
| Standard | ~75–90 min | 全开 + 两轮交互（Token / U-curve 或 ReAct / Quiz） |

- **原则层（必讲）**：机制、失效模式、可迁移设计动作。
- **案例层（脚注）**：具体窗口容量、33K 触发阈值与 9 段压缩模板、RetroForge（`\$9` vs. `\$200`）及 Opus 4.6 DAW（`\$124.70`）成本拆解。
- **Deliberate Gaps (Next Module)**：Tool/function-calling 形式化 · 记忆分层 · 权限/HITL/沙箱 · Agent 评测 · RAG 全链路。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Concepts**: [tokens](../../concepts/behavioral-science/tokens.md) | [attention-budget](../../concepts/behavioral-science/attention-budget.md) | [context-rot](../../concepts/behavioral-science/context-rot.md) | [lost-in-the-middle-effect](../../concepts/behavioral-science/lost-in-the-middle-effect.md) | [react-agent-architecture](../../concepts/behavioral-science/react-agent-architecture.md) | [loop-engineering](../../concepts/behavioral-science/loop-engineering.md) | [context-engineering](../../concepts/behavioral-science/context-engineering.md) | [agent-harness](../../concepts/behavioral-science/agent-harness.md) | [llm-hallucination](../../concepts/behavioral-science/llm-hallucination.md) | [neural-artifacts](../../concepts/noetic-science/neural-artifacts.md) | [vision-superhighway](../../concepts/noetic-science/vision-superhighway.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [attention-is-all-you-need](../../summaries/behavioral-science/attention-is-all-you-need.md) | [react-synergizing-reasoning-and-acting](../../summaries/behavioral-science/react-synergizing-reasoning-and-acting.md) | [loop-engineering-getting-started-with-loops](../../summaries/behavioral-science/loop-engineering-getting-started-with-loops.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md) | [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [harness-design-long-running-apps](../../summaries/behavioral-science/harness-design-long-running-apps.md) | [sirens-song-llm-hallucination-survey](../../summaries/behavioral-science/sirens-song-llm-hallucination-survey.md) | [why-language-models-hallucinate](../../summaries/behavioral-science/why-language-models-hallucinate.md)