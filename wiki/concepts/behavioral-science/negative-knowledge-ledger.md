---
title: "Negative-Knowledge Ledger (负向知识账本)"
type: "concept"
tier: "L1"
aliases:
  - "Negative-Knowledge Frontier"
  - "Skill Impact Ledger"
  - "负向知识账本"
origin: "dream | 2026-12-05"
tags:
  - "negative-knowledge"
  - "asymmetric-rollback"
  - "wikiskill"
  - "agent-memory"
  - "schema-evolution"
  - "behavioral-science"
---

# Negative-Knowledge Ledger (负向知识账本)

> [!NOTE]
> **Negative-Knowledge Ledger（负向知识账本）** 是一种专为自演进智能体系统设计的**只追加、永不随代码/指令回滚的失败边界记录层**：当某次技能补丁、工作流改写或宪法规则试验因评估回归而被回滚时，被拒方案、回归差值（$\Delta\mathcal{R}$）与根因诊断被永久固化到知识库中，从而将“试错损耗”转化为可复用的搜索剪枝约束 [source: google-knowledge-compiler-summary | as-of: 2026-12-05] [source: components-of-agent-memory | as-of: 2026-11-06]。

---

## 🧠 三大体系的跨源汇聚

> [!INSIGHT] 负向知识账本是“可回滚执行面”与“不可回滚记忆面”解耦的必然产物
> 1. **Google `knowledge-compiler`（[WikiSkill](asymmetric-rollback-skill-evolution.md)）**：确立数学上的**非对称回滚不变量**——验证失败（$\mathcal{R}(S_k) \le \mathcal{R}_{\text{best}}$）时立即回滚 `SKILL.md` 至 $S_{k-1}$，但永久保留 `wiki/skill-impact.md`（SHA-256 CAS 保护）中的拒绝记录与回归归因 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。
> 2. **Anthropic Agent Memory（CL-Bench / LAB 失败反思）**：在 CL-Bench 上发现前沿模型自发记录“已验证规则 + 陷阱警告”才能闭环（Opus 5.5：`0.655 → 0.838`），但同时通过 **[salience-steering-paradox](salience-steering-paradox.md)** 证明**不能**用刚性内容配额（如“只记录失败”，Opus 5 暴跌 `−0.234`）强制筛选主记忆——因此负向知识应独立成专门的演进账本，而非扭曲通用记忆的显著性判断 [source: components-of-agent-memory | as-of: 2026-11-06]。
> 3. **Heart Universe Cognitive OS v2.0**：已通过 `wiki/escalations.md`（事实矛盾登记）、`wiki/maintenance/audit_feedback.json`（碳基视觉审计驳回）与 `schema.lock`（宪法哈希锁）保护静态真值，但在技能脚本（`.agents/skills/`）与提示词迭代维度上尚未沉淀结构化的“被拒变更账本” [source: anthropic-vs-heart-universe-wiki-synthesis | as-of: 2026-12-05]。

---

## ⚙️ 工程不变量与最小结构

要让负向知识账本真正防止 Agent 循环撞墙，必须满足四项约束：

1. **回滚非对称性**：`git revert` 或技能回滚仅作用于可执行层（`SKILL.md`、脚本、`GEMINI.md` 草案），**绝不抹除账本条目**。
2. **验证期隔离（Failure Mode Isolation）**：评测候选技能时，隔离推理智能体直读诊断账本，迫使其暴露真实指令缺陷；仅在**生成下一代补丁（Proposer 阶段）**时向提议者暴露负向边界 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。
3. **原子落盘与人类红线**：写入账本采用 SHA-256 CAS 或追加日志避免并发覆盖；所有对可执行规则的采纳仍须经碳基显式审阅落锁（参见 **[2026-05-17-human-agent-co-adaptive-noetic-engineering](../../syntheses/philosophy-epistemology/2026-05-17-human-agent-co-adaptive-noetic-engineering.md)**）。
4. **最小字段**：`date`、`target_skill_or_schema`、`hypothesis_diff`、`eval_delta`（定量/定性回归）、`root_cause`、`do_not_repeat_constraint`。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [asymmetric-rollback-skill-evolution](asymmetric-rollback-skill-evolution.md) | [salience-steering-paradox](salience-steering-paradox.md) | [agent-memory](agent-memory.md) | [agent-dreaming](agent-dreaming.md) | [agent-harness](agent-harness.md) | [wiki-architecture](../philosophy-epistemology/wiki-architecture.md)
> - **Entities**: [google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md) | [anthropic](../../entities/projects/anthropic.md) | [heart-universe-wiki](../../entities/projects/heart-universe-wiki.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [google-knowledge-compiler-summary](../../summaries/behavioral-science/google-knowledge-compiler-summary.md) | [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md)
> - **L3 Syntheses**: [compiled-wiki-tri-pole-architecture-synthesis](../../syntheses/behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md) | [anthropic-vs-heart-universe-wiki-synthesis](../../syntheses/behavioral-science/anthropic-vs-heart-universe-wiki-synthesis.md)