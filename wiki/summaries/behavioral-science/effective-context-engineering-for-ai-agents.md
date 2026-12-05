---
title: "Effective context engineering for AI agents"
type: "summary"
tier: "L2"
origin: "ingest | raw/clippings/2026/07/18/effective-context-engineering-for-ai-agents.md"
author: "[[anthropic]]"
published: 2026-07-18
updated_at: "2026-12-05"
tags:
  - "context-engineering"
  - "prompt-engineering"
  - "attention-budget"
  - "ai-agents"
---

# Effective context engineering for AI agents

> [!NOTE]
> 本 L2 Summary 重编自 Anthropic Applied AI 团队（Prithvi Rajasekaran、Ethan Dixon、Carly Ryan、Jeremy Hadfield 等）工程指南。文章确立了从静态 Prompt Engineering 向动态 **[context-engineering](../../concepts/behavioral-science/context-engineering.md)** 的范式演进：在有限 **[attention-budget](../../concepts/behavioral-science/attention-budget.md)** 与 **[context-rot](../../concepts/behavioral-science/context-rot.md)** 约束下，核心工程目标是**在每一步推理中配置“能最大化期望行为概率的最小高信号 Token 集合”** [source: effective-context-engineering-for-ai-agents | as-of: 2026-07-18]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（上下文衰减是梯度而非悬崖）**：受 [transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md) $n^2$ 成对注意力稀释、短序列偏重训练分布及位置编码插值退化三重约束，**[context-rot](../../concepts/behavioral-science/context-rot.md)** 在所有模型上都表现为随长度递增的渐进式召回与长程推理精度下降——单纯等待更大窗口无法根治上下文污染。
* **Atom 2（系统提示词的“合适海拔”法则）**：最佳系统提示位于两个极端之间的“金发姑娘区”——既避免脆弱硬编码 `if-else` 逻辑，又避免过度空泛、错误假设共享语境的指令；应先用最强模型测试最小提示，再基于实测失败模式增量补充约束与示例。
* **Atom 3（工具设计的“人类可判别底线”）**：工具集合必须极简且功能无重叠——**如果一名人类工程师都无法明确判断某场景该调哪个工具，绝不能指望 AI Agent 做得更好**；臃肿工具集直接导致决策歧义与长程上下文难以修剪。
* **Atom 4（“即时引用 + 渐进披露”替代全量预加载 RAG）**：只向上下文注入轻量指针（文件路径、查询名、链接），由 Agent 运行时用 `glob`/`grep`/`head`/`tail` 按需加载；目录层级、命名约定、文件大小与时间戳本身即为高价值隐式元数据（Claude Code 采用 `CLAUDE.md` 静态预载 + 工具即时探索的混合策略）。
* **Atom 5（长程三原语按任务形态严格分工）**：**[compaction](../../concepts/behavioral-science/compaction.md)** 适配多轮往返对话（先追高召回再提纯精度，最轻量安全形态是**清除历史工具返回结果**）；**[structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md)** 适配带清晰里程碑的迭代开发；**Sub-Agent 架构** 适配高噪并行探索（子代理消耗数万 token，仅向主代理返回 `1,000–2,000` token 精炼摘要）。

---

## 🎯 1. 从提示工程到上下文工程

* **定义跃迁**：Prompt Engineering 聚焦一次性编写静态系统指令；**[context-engineering](../../concepts/behavioral-science/context-engineering.md)** 是在 Agent 多轮循环中**迭代策展整个推理状态**（系统指令、工具定义、MCP 资源、外部数据、消息历史），核心定义是“*finding the smallest possible set of high-signal tokens that maximize the likelihood of some desired outcome*”。
* **精炼上下文三要素**：
  1. **System Prompts**：用 XML 标签或 Markdown 标题清晰分节（`<background_information>`、`<instructions>`、`## Tool guidance`），但随模型变强格式敏感度递减；“minimal ≠ short”，关键是信息完备且零冗余。
  2. **Minimalist Tools**：自包含、容错强、参数无歧义且返回 token 高效。
  3. **Canonical Examples**：用少量多样化典范示例（“一图胜千言”），切忌把所有边界情况塞进提示词清单。

---

## 🔄 2. 动态检索与渐进披露（Just-in-Time Progressive Disclosure）

* **运行机制**：类似人类用文件系统、收件箱和书签外置记忆，Agent 通过观察目录结构（如 `tests/test_utils.py` vs `src/core_logic/test_utils.py`）、文件体量与时间戳逐层组装工作记忆，绕开静态嵌入索引过期与复杂语法树维护难题。
* **权衡与混合策略**：运行时探索比预计算检索更慢，且需要良好工具与启发式防止走入死胡同；对内容变化较慢的法律/金融或代码库场景，采用**混合模式**最优（如 Claude Code 预加载 `CLAUDE.md` 静态锚点 + 运行时 `glob`/`grep` 动态取数）。

---

## 🧠 3. 超长程任务三大上下文架构

| 长程机制 | 核心实现与 Anthropic 工程细节 | 最佳适用场景 |
| :--- | :--- | :--- |
| **[compaction](../../concepts/behavioral-science/compaction.md)（上下文压缩）** | 逼近上限时汇总历史并重启窗口；Claude Code 保留架构决策、未解 Bug、实现细节及**最近访问的 5 个文件**，丢弃冗余工具输出；最安全轻量的起点是 **Tool Result Clearing**（清除深层历史工具原文）；调优先保召回再提精度 | 需要密集往返交互的连续对话型长程任务 |
| **[structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md)（结构化记事本）** | Agent 周期性向外部文件写状态（如 `NOTES.md` / To-Do List）并在上下文重置后回读；*Claude Plays Pokémon* 无需结构提示即自主维护 1,234 步练级计数、区域地图与克制策略；随 Sonnet 4.5 在平台推出基于文件的 Memory Tool Beta | 具备清晰阶段里程碑的迭代式工程与长程策略 |
| **Sub-Agent 架构** | 主代理统筹高层计划，子代理在干净窗口中深入探索数万 token，仅返回 **`1,000–2,000` token** 压缩综述，实现探索噪声与主线综合的关注点分离 | 需要并行探索与多源交叉分析的复杂研究任务 |

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [context-engineering](../../concepts/behavioral-science/context-engineering.md) | [context-rot](../../concepts/behavioral-science/context-rot.md) | [attention-budget](../../concepts/behavioral-science/attention-budget.md) | [compaction](../../concepts/behavioral-science/compaction.md) | [structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md) | [transformer-architecture](../../concepts/behavioral-science/transformer-architecture.md) | [retrieval-augmented-generation](../../concepts/behavioral-science/retrieval-augmented-generation.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [claude-code](../../entities/projects/claude-code.md) | [prithvi-rajasekaran](../../entities/people/prithvi-rajasekaran.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)