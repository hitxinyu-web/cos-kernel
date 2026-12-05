---
title: Voyager (Wang et al., 2023)
type: entity
origin: ingest | raw/papers/2025/01/01/self-evolving-agents-survey.md
tier: L1
---

# 🛸 Voyager (航海家)

**Voyager** 是由 Guanzhi Wang 等人在 2023 年推出的首个在 Minecraft 中实现“终身学习”的 LLM 驱动代理人。

## 🌟 核心贡献 (Intellectual Core)

### 1. 自动课程 (Automatic Curriculum)
- 根据当前状态（状态观察/状态估计），动态提出下一个探索目标，而非依赖预置任务。

### 2. 技能库进化 (Skill Library / Tools)
- **发现与改进**: 编写 Python 代码来执行动作 -> 自主测试 -> 通过编译器反馈进行 Debug。
- **持久化**: 成功的技能代码被保存为 JavaScript 文件，成为“永不忘记”的 API 工具箱。

### 3. 跨任务记忆 (Long-term Memory)
- 技能库作为外挂记忆存在。遇到新任务时，检索并重用旧技能，而非从零开始，实现了知识的复利累积。

---

## ⛓️ 与其它节点的连接 (Connections)

- **继承了 [vannevar-bush](../people/vannevar-bush.md) 的构想**: 实现了一个可执行的、能自动建立“联想轨迹”的工具库。
- **践行了 [self-evolution-loci](../../concepts/philosophy-epistemology/self-evolution-loci.md)**: 重点在于“工具进化”和“架构进化”，而模型权重（GPT-4）保持不变。
- **与 [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md) 的同质性**: Voyager 是在“执行域”构建 Wiki（技能库），而本项目是在“知识域”构建 Wiki。

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [andrej-karpathy](../people/andrej-karpathy.md) | [vannevar-bush](../people/vannevar-bush.md) | [voyager-agent](voyager-agent.md)
> - **Concepts**: [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) | [operations-workflow](../../concepts/philosophy-epistemology/operations-workflow.md) | [knowledge-persistence](../../concepts/philosophy-epistemology/knowledge-persistence.md) | [self-evolution-loci](../../concepts/philosophy-epistemology/self-evolution-loci.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md) | [self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md)
> - **L3 Syntheses**: [llm-wiki-synthesis](../../syntheses/philosophy-epistemology/llm-wiki-synthesis.md)