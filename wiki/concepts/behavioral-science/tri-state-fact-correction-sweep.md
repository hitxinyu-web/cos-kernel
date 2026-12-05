---
title: "Tri-State Fact Correction Sweep"
type: "concept"
tier: "L1"
aliases:
  - "Write-Correctness Laws"
  - "Tri-State Fact Sweep"
  - "三态事实纠偏扫描"
origin: "ingest | raw/projects/google-knowledge-compiler/2026/12/05/skills/vault-correct/SKILL.md"
tags:
  - "vault-correct"
  - "write-correctness"
  - "fact-correction"
  - "cas"
  - "wiki-architecture"
  - "behavioral-science"
---

# Tri-State Fact Correction Sweep

> [!NOTE]
> **Tri-State Fact Correction Sweep（三态事实纠偏扫描 / Write-Correctness Laws）** 是 **[google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md)**（`vault-correct`）提出的一套知识库事实更新安全协议：当项目事实、指标或架构决策变更时，将全库命中页面划分为**权威态、活跃复述态与历史留痕态**三类分别处置，在不篡改历史档案的前提下根除跨页过时陈述与矛盾漂移 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

## ⚖️ 三态分类与差异化处置

1. **`AUTHORITATIVE`（单一权威真源）**：位于 `wiki/entities/` 或 `wiki/concepts/` 的目标规范页，原地更新为最新事实并刷新 `updated:` 时间戳 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。
2. **`RESTATEMENT`（活跃复述页）**：其他仍在演化的活页中重复出现的过时陈述，不简单复制粘贴新数字，而是**重构为指向权威页的链接（`[[Target]]`）**，从源头消除多处冗余复述造成的后续漂移。
3. **`HISTORICAL`（不可变历史档案）**：`raw/`、`archive/`、`meetings/`、`journal/`、`incidents/`、`wiki/sources/`、文件名含 `YYYY-MM-DD` / `(YYYY-MM)` 的定格记录、`status` 为 `deprecated`/`superseded`/`archived`/`completed`/`done` 的页面，以及 `log.md` 既有历史条目——**逐字节零改动** [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

## 🛡️ 五道写入安全硬护栏

* **Plan-by-Default 与显式 `--stale`**：不传 `--apply` 时仅执行只读扫描与 Unified Diff 预览（`0` 文件写入），且强制要求显式指定 `--stale "<old>"`，禁止模糊启发式猜词替换。
* **保留指令与配置硬排除**：`GEMINI.md`、`AGENTS.md`、`CLAUDE.md`、`purpose.md`、库内任意位置的 `SKILL.md`、`index.md`、`hooks.json`、`plugin.json`、`skills/`、`rules/`、点目录及符号链接均不可被自动改写。
* **语法区遮罩（Masking）**：替换前先隔离 YAML frontmatter、围栏代码块、行内反引号代码与既有 `[[wikilinks]]`，避免误伤元数据或二次嵌套链接。
* **SHA-256 原子 CAS 写入**：执行 `--apply` 时逐文件校验预读 SHA-256 摘要，通过临时文件 + `fsync` + `os.replace` 原子替换；一旦检测到并发修改立即以退出码 `2` 中止。
* **表格管道符不变量**：插入带别名的链接时严禁转义管道符（始终 `[[Target|Alias]]`）[source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [open-knowledge-format](open-knowledge-format.md) | [wiki-architecture](../philosophy-epistemology/wiki-architecture.md) | [agent-memory](agent-memory.md) | [lineage-purity](../philosophy-epistemology/lineage-purity.md)
> - **Entities**: [google](../../entities/projects/google.md) | [google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [google-knowledge-compiler-summary](../../summaries/behavioral-science/google-knowledge-compiler-summary.md)