---
title: 'Summary: A Survey of Self-Evolving Agents (2025/2026)'
type: summary
level: L2
source: '[[self-evolving-agents-survey]]'
tags:
- ai-agents
- self-evolution
- cognitive-architecture
tier: L2
origin: "ingest | raw/papers/2025/01/01/self-evolving-agents-survey.md"
---
# 📑 Summary: A Survey of Self-Evolving Agents

这篇文章是关于“自我进化代理人（Self-Evolving Agents）”的第一份系统性综述，提出了代理人从静态模型向 **人工超智能 (ASI)** 进化的路线图。

## 核心框架：维度模型 (The 4-W Framework)

文章将代理人的进化拆解为四个关键轴线：

### 1. What to Evolve (进化位点)
- **Models (模型内核)**: 通过自生成数据、环境反馈或文本梯度（TextGrad）直接修改模型权重。
- **Context (上下文)**: 包括 **Memory (记忆)** 的动态增删改（如 Mem0）和 **Prompt (提示词)** 的自动优化。
- **Tools (工具箱)**: 从工具使用者进化为工具制造者（Tool-Makers），具备工具的发现、磨练与管理能力。
- **Architecture (架构)**: 自动发现和优化工作流拓扑（如 AFlow、ADAS）。

### 2. When to Evolve (进化时机)
- **Intra-test-time (测试中进化)**: 在解决具体任务的**当下**进行即时调整，追求单点任务的成功。
- **Inter-test-time (测试间进化)**: 在任务完成后，回顾经验，进行回顾性的权重更新或策略沉淀。

### 3. How to Evolve (进化方法)
- **Reward-based (奖励驱动)**: 文本反馈、环境反馈、内部信心度或隐性奖励。
- **Imitation (模仿驱动)**: 跨代理人学习，或者将过去的成功轨迹作为示范。
- **Population (种群驱动)**: 类似生物进化，通过变异、交叉和竞争筛选出最强拓扑。

### 4. Where to Evolve (应用领域)
- 涵盖代码生成、医疗、金融、教育等需要持续适应性的垂直场景。

## 💡 Wiki 启示录

本论文为 **LLM-Wiki** 提供了关键理论支撑：
1.  **经验积累即进化**: 论文强调“经验依赖型更新”是区分静态 RAG 和自我进化系统的分水岭。
2.  **Locus of Evolution**: 本 Wiki 的 `concepts/` 和 `entities/` 节点正是“Context 进化”的具体体现。
3.  **安全围栏**: 论文提出的 `Table 12` 合规清单，为本 Wiki 未来引入自动化审计（Lint）提供了标准。

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Derivative Nodes (衍生节点)
> - **Entities**: [voyager-agent](../../entities/ai-agents/voyager-agent.md)
> - **Concepts**: [self-evolution-loci](../../concepts/philosophy-epistemology/self-evolution-loci.md)

> [!SUMMARY] 📈 Upward Tiers (纵轴梯度)
> - **L3 Syntheses**: [llm-wiki-synthesis](../../syntheses/philosophy-epistemology/llm-wiki-synthesis.md)