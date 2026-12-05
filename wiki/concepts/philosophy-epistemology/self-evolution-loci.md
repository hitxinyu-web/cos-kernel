---
title: Self-Evolution Loci (进化位点)
type: concept
level: L1
tier: L1
origin: dream | 2026-05-18
---
# 🧬 Self-Evolution Loci (进化位点)

“进化位点”指的是代理人系统中能够根据经验进行**自主、持久修改**的内部状态。在 2026 年的《Self-Evolving Agents Survey》中，这些位点被划分为四个支柱：

## 1. Models (模型内核)
模型参数本身的进化。
- **机制**: 自生数据监督、在线强化学习。
- **目标**: 优化底层策略（Policy）。

## 2. Context (上下文/记忆)
这是最活跃的进化位点，也是本 Wiki 关注的核心。
- **Memory**: 长期记忆的增删改（ADD/MERGE/DELETE），将经验沉淀为知识。
- **Prompt Optimization**: 提示词的自动演进。

## 3. Tools (工具集)
代理人从工具使用者（Tool-User）向工具制造者（Tool-Maker）的跨越。
- **机制**: 发现功能缺口 -> 编写代码 -> 磨练并保存为 API（Skill Mastery）。

## 4. Architecture (架构工作流)
系统拓扑结构的自我优化。
- **机制**: 自动重组代理人之间的协作模式（Workflow Optimization），如从线性链式转变为复杂的自适应图。

## 💡 深度联系
- **与 [knowledge-persistence](knowledge-persistence.md) 的关系**: 记忆進化（Context Evolution）是知识持久化的实现手段。
- **与 [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md) 的关系**: Wiki 结构本身就是一个可进化的 Context 容器。

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [andrej-karpathy](../../entities/people/andrej-karpathy.md) | [vannevar-bush](../../entities/people/vannevar-bush.md) | [voyager-agent](../../entities/ai-agents/voyager-agent.md)
> - **Concepts**: [wiki-architecture](wiki-architecture.md) | [operations-workflow](operations-workflow.md) | [knowledge-persistence](knowledge-persistence.md) | [self-evolution-loci](self-evolution-loci.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md) | [self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md)
> - **L3 Syntheses**: [llm-wiki-synthesis](../../syntheses/philosophy-epistemology/llm-wiki-synthesis.md)