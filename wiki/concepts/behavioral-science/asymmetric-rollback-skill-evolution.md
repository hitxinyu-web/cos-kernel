---
title: "Asymmetric Rollback Skill Evolution (WikiSkill)"
type: "concept"
tier: "L1"
aliases:
  - "WikiSkill"
  - "Asymmetric Rollback Invariant"
  - "非对称回滚技能演进"
origin: "ingest | raw/projects/google-knowledge-compiler/2026/12/05/docs/wikiskill_framework.md"
tags:
  - "wikiskill"
  - "asymmetric-rollback"
  - "skill-evolution"
  - "agent-memory"
  - "negative-knowledge"
  - "behavioral-science"
---

# Asymmetric Rollback Skill Evolution (WikiSkill)

> [!NOTE]
> **Asymmetric Rollback Skill Evolution（WikiSkill 非对称回滚技能演进）** 源自 Google Research 与 Virginia Tech 提出的 *WikiSkill* 框架（Tang et al., 2026, `arXiv:2608.27454`）并在 **[google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md)** 中工程落地：通过将**原始轨迹、持久诊断 Wiki、可执行技能**三层解耦，在技能迭代失败时实行**“代码/指令回滚，但 Wiki 永不回滚”**的不对称机制，将失败转化为持久的负向知识边界 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

## 🏛️ 三层关注点分离

传统智能体自我改进方法（如 EvoSkill、Trace2Skill、SkillOpt）将执行轨迹、诊断知识与可执行技能混为一谈，容易陷入上下文膨胀与重复试错。WikiSkill 将其拆解为三层 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]：

1. **Layer 1 · 原始轨迹层（`raw/` + `error_traces.jsonl`）**：只追加、不可变的工具执行栈与错误负载（通过 `PostToolUse` 钩子被动脱敏采集）。
2. **Layer 2 · 持久知识图谱与负向知识账本（`wiki/patterns/` + `wiki/skill-impact.md`）**：由 Wiki 维护者 $M_W$ 编译错误模式与历史被拒尝试。
3. **Layer 3 · 可执行指令层（`skills/*/SKILL.md`）**：由技能提议者 $M_P$ 结合当前技能、错误模式与历史失败账本生成原子 Unified Diff 补丁 $P_k$。

---

## ⚖️ 核心数学不变量与隔离原则

### 1. 非对称回滚不变量（Asymmetric Rollback Invariant）
当候选技能 $S_k = S_{k-1} \oplus P_k$ 在离线验证任务集 $\mathcal{T}_{\text{val},k}$ 上测得验证回报 $\mathcal{R}(S_k)$ 时 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]：

$$\text{Decision} = \begin{cases}
\text{Accept}: \text{保留 } S_k,\; \mathcal{R}_{\text{best}} \leftarrow \mathcal{R}(S_k) & \text{if } \mathcal{R}(S_k) > \mathcal{R}_{\text{best}} \\
\text{Reject}: S_k \leftarrow S_{k-1} \text{（回滚指令）},\; \text{永久写入 Wiki} & \text{if } \mathcal{R}(S_k) \le \mathcal{R}_{\text{best}}
\end{cases}$$

* **可执行技能回滚**：`SKILL.md` 立即恢复至已知最优检查点 $S_{k-1}$。
* **Wiki 永不回滚**：被拒绝的补丁 $P_k$、回归差值 $\Delta\mathcal{R}$ 与失败归因永久记录于 `wiki/skill-impact.md`（SHA-256 CAS 保护）与 `log.md`，形成**负向知识前沿（Negative-Knowledge Frontier）**，阻止后续 Agent 重复撞墙。

### 2. 失败模式隔离不变量（Failure Mode Isolation Invariant）
验证推演期间，推理智能体 $M_I$ 只能依据当前活跃技能 $S_k$ 与工具执行，**严禁直接读取 `wiki/patterns/` 或诊断笔记**——否则智能体会借助 Wiki 绕过缺陷技能，掩盖真实指令漏洞并拉低最终技能质量 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

### 3. 人类审阅红线
在 `knowledge-compiler` 的工程实现中，任何分析脚本、评估器或生命周期钩子均**不得在缺乏显式人工审阅的情况下无人值守改写 `SKILL.md`、`AGENTS.md` 或 `GEMINI.md`**（与本库 `GEMINI.md` §7 宪法演进原则高度同构）[source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-memory](agent-memory.md) | [agent-dreaming](agent-dreaming.md) | [agent-harness](agent-harness.md) | [wiki-architecture](../philosophy-epistemology/wiki-architecture.md) | [open-knowledge-format](open-knowledge-format.md)
> - **Entities**: [google](../../entities/projects/google.md) | [google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [google-knowledge-compiler-summary](../../summaries/behavioral-science/google-knowledge-compiler-summary.md)