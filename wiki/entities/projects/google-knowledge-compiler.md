---
title: "Google Cloud Knowledge Compiler"
type: "tool"
tier: "L1"
category: "projects"
aliases:
  - "Knowledge Compiler"
  - "GoogleCloudPlatform/knowledge-compiler"
origin: "ingest | raw/projects/google-knowledge-compiler/2026/12/05/README.md"
tags:
  - "google-cloud"
  - "knowledge-compiler"
  - "okf"
  - "llm-wiki"
  - "agent-memory"
---

# Google Cloud Knowledge Compiler

> [!NOTE]
> **Google Cloud Knowledge Compiler**（`GoogleCloudPlatform/knowledge-compiler`，Apache-2.0，`v1.3.2`）是 **[google](google.md)** Cloud 推出的本地优先 AI Agent 持久记忆编译器与插件套件，面向 Antigravity、Gemini CLI、Claude Code、Codex、Cursor 与 **[obsidian](obsidian.md)** [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

## 🛠️ 核心能力与架构特征

* **标准互操作**：原生实现 **[OKF v0.3](../../concepts/behavioral-science/open-knowledge-format.md)**（兼容 `v0.2`），提供 `vault-lint --fix --migrate-v03 --portable-links` 一键迁移与 RFC 3986 相对链接互操作。
* **完整工具链与技能**：打包 10 个可移植 `SKILL.md`、12 个冻结 `vault-*`/`kc-*` CLI、3 个默认关闭的生命周期钩子（`hooks.json`）、纯内存多字段 Okapi BM25 检索（`vault-query`），以及 100% 离线 `127.0.0.1:8765` 60 FPS 2D/3D WebGL 知识图谱工作台（`vault-graph`）。
* **工程化治理原语**：内置 **[tri-state-fact-correction-sweep](../../concepts/behavioral-science/tri-state-fact-correction-sweep.md)**（`vault-correct`，SHA-256 CAS 原子写入）、**[asymmetric-rollback-skill-evolution](../../concepts/behavioral-science/asymmetric-rollback-skill-evolution.md)**（`/wikiskill` 离线评估与 `wiki/skill-impact.md` 负向知识账本），以及面向团队模式共享的 Fail-Closed DLP 脱敏门禁（`vault-sync-patterns` + `vault-sanitize-check`）[source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [open-knowledge-format](../../concepts/behavioral-science/open-knowledge-format.md) | [asymmetric-rollback-skill-evolution](../../concepts/behavioral-science/asymmetric-rollback-skill-evolution.md) | [tri-state-fact-correction-sweep](../../concepts/behavioral-science/tri-state-fact-correction-sweep.md) | [agent-memory](../../concepts/behavioral-science/agent-memory.md) | [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md)
> - **Entities**: [google](google.md) | [obsidian](obsidian.md) | [claude-managed-agents](claude-managed-agents.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [google-knowledge-compiler-summary](../../summaries/behavioral-science/google-knowledge-compiler-summary.md)