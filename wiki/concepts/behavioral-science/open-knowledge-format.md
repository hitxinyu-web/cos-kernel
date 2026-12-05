---
title: "Open Knowledge Format (OKF v0.3)"
type: "concept"
tier: "L1"
aliases:
  - "OKF"
  - "OKF v0.3"
  - "Open Knowledge Format"
origin: "ingest | raw/projects/google-knowledge-compiler/2026/12/05/skills/ingest/references/okf_spec.md"
tags:
  - "open-knowledge-format"
  - "okf"
  - "llm-wiki"
  - "wiki-architecture"
  - "interoperability"
  - "behavioral-science"
---

# Open Knowledge Format (OKF v0.3)

> [!NOTE]
> **Open Knowledge Format（OKF v0.3）** 是由 **[google](../../entities/projects/google.md)** Cloud 推动的开放标准，面向由 AI 维护的本地编译型 Markdown 知识库（Compiled LLM-Wiki），旨在实现“一次编译、随处消费（Compile Once, Consume Anywhere）”——让通用验证器、多类 AI 编程智能体、GitHub 与 **[obsidian](../../entities/projects/obsidian.md)** 共享同一无锁定的语义图谱 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。

---

## 🏛️ 核心结构规范（OKF v0.3 §4–§10）

1. **明确束根与渐进披露保留文件（§8–§9）**：
   * 束根（`bundle_root: "."`）存放声明 `okf_version: "0.3"`、`title`、`description` 的根 `index.md`（约 `~500` tokens 供 Agent 首屏扫描），以及**不含 YAML frontmatter** 的 `log.md`（按最新日期倒序使用 `## YYYY-MM-DD` 标题）与子目录目录页 `wiki/index.md`、`wiki/<subdir>/index.md` [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。
   * 零库内数据库污染：不向 `$VAULT/` 写入 `.sqlite` 或持久化检索索引，保持纯 UTF-8 Markdown + YAML 可读性。
2. **可移植路径与链接体系（§6.2 / §12.1）**：
   * 路径字段（`sources[].resource`、`superseded_by` 等）以 `/` 开头表示从束根解析，裸路径则相对当前文件目录解析。
   * 一等支持标准 RFC 3986 `%20` 编码的相对 `.md` 链接（`[Label](../dir/Note%20Name.md)`），兼容 GitHub 原生跳转与 Obsidian，同时向后兼容 `[[wikilinks]]`（并规定 Markdown 表格内禁止转义管道符，应写 `[[Target|Alias]]` 而非 `[[Target\|Alias]]`）[source: google-knowledge-compiler-summary | as-of: 2026-12-05]。
3. **5 类有向认识论扩展边（§4.1 `x-kc-*`）**：
   * 在 YAML frontmatter 中以命名空间键显式编码知识关系：`x-kc-corroborates`（佐证）、`x-kc-complements`（互补）、`x-kc-extends`（延伸）、`x-kc-contradicts`（矛盾）、`x-kc-supersedes`（取代），并配合 `status: deprecated` + `superseded_by` 构建显式废弃替换链 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。
4. **信任新鲜度与 Fail-Closed 过时校验（§5.3 / §5.5 / §7）**：
   * 参与者（actor）区分 `human:`、`team:`、`process:` 与 `<tool>/<ver>`；Agent 自动生成的笔记不得预设 `verified:`。
   * 只有当 `verified[].at >= generated.at`（当前验证不早于生成时间）时，才授予 `human-reviewed` 或 `machine-confirmed` 信任等级；无法解析的 `stale_after` 时间戳按 **fail-closed** 判定为已过时 [source: google-knowledge-compiler-summary | as-of: 2026-12-05]。
5. **可验证计算笔记（Attested Computation，§10）**：
   * 支持 `type: Attested Computation`，在 frontmatter 中记录 `parameters`、`executor`、`attester` 并校验 `# Computation` 代码块数量，使计算型结论具备可复现审计链。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [wiki-architecture](../philosophy-epistemology/wiki-architecture.md) | [agent-memory](agent-memory.md) | [lineage-purity](../philosophy-epistemology/lineage-purity.md) | [tri-state-fact-correction-sweep](tri-state-fact-correction-sweep.md)
> - **Entities**: [google](../../entities/projects/google.md) | [google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md) | [obsidian](../../entities/projects/obsidian.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [google-knowledge-compiler-summary](../../summaries/behavioral-science/google-knowledge-compiler-summary.md)