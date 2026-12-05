---
title: "Google Cloud Knowledge Compiler (v1.3.2) — OKF v0.3 Persistent Agent Memory & WikiSkill Architecture"
type: "summary"
tier: "L2"
origin: "ingest | raw/projects/google-knowledge-compiler/2026/12/05/README.md"
published: 2026-12-03
tags:
  - "knowledge-compiler"
  - "open-knowledge-format"
  - "okf-v0.3"
  - "wikiskill"
  - "agent-memory"
  - "llm-wiki"
  - "behavioral-science"
---

# Google Cloud Knowledge Compiler (v1.3.2)

> [!NOTE]
> 本 L2 Summary 提炼自 **[google](../../entities/projects/google.md)**（GoogleCloudPlatform）开源的 **[google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md)**（`v1.3.2`，`commit 8d6e9e01`，Apache-2.0，Python `>=3.10`，130 文件 / 3.5 MB）。该项目将 Karpathy 的 compiled LLM-Wiki 模式工程化为一个 100% 本地优先、零云端依赖的跨 Agent 插件与 CLI 套件，围绕 **[OKF v0.3](../../concepts/behavioral-science/open-knowledge-format.md)** 标准、**[三态事实纠偏扫描](../../concepts/behavioral-science/tri-state-fact-correction-sweep.md)**、**[WikiSkill 非对称回滚演进](../../concepts/behavioral-science/asymmetric-rollback-skill-evolution.md)** 与零 CDN 60 FPS 3D WebGL 图谱工作台构建持久可审阅的 **[agent-memory](../../concepts/behavioral-science/agent-memory.md)**。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（零库内索引污染与可移植性优先）**：用纯内存多字段 Okapi BM25（`vault-query`）+ RFC 3986 `%20` 相对 `.md` 链接替代 `.sqlite` 库内数据库与私有 `[[wikilink]]`，可使同一知识库在 GitHub、Obsidian 与多厂商 Agent 间零锁死消费。
* **Atom 2（信任新鲜度必须单调且 Fail-Closed）**：只有当 `verified[].at >= generated.at` 时文档才具备 `human-reviewed` / `machine-confirmed` 信任等级，且无法解析的 `stale_after` 必须 fail-closed 判为过时，从而阻断 LLM 写回静默继承旧人工背书。
* **Atom 3（三态事实纠偏守恒）**：修改活跃事实时将文件严格划分为 `AUTHORITATIVE` / `RESTATEMENT` / `HISTORICAL` 并配合预读 SHA-256 CAS 原子替换，可在清除多处过时复述的同时保证 `raw/`、`wiki/sources/` 与历史日志逐字节零篡改。
* **Atom 4（非对称回滚 + 失败模式隔离）**：技能进化中仅回滚回归的可执行 `SKILL.md`、永不回滚记录失败根因的 Wiki 账本（`wiki/skill-impact.md`），并在验证期隔离推理智能体 $M_I$ 对 `wiki/patterns/` 的直读，才能防止循环试错并暴露真实指令缺陷。
* **Atom 5（离线隐私需通过套接字级可复现测试证明）**：用 `monkeypatch socket.socket` 阻断全部网络调用的自动化门禁（`test_gate1_offline_plane1_socket_blocked`）+ `$XDG_STATE_HOME` 运行态外置，比文字声明更能硬保障 100% 本地优先。

---

## 🏗️ 1. 系统总览与封装面（1.x Frozen Surface）

* **跨平台分发**：支持 Antigravity 一键插件安装（`agy plugin install https://github.com/GoogleCloudPlatform/knowledge-compiler`，零 `pip install` 即可运行核心流）、Gemini CLI / Claude Code / Codex / Cursor 可移植技能包，以及独立 CLI / CI 管线。
* **冻结组件清单（`STABILITY.md`）**：
  * **10 个可移植 Agent Skills**（`skills/*/SKILL.md`）：`knowledge-compiler`、`ingest`、`distill-session`、`vault-correct`、`vault-query`、`vault-lint`、`vault-graph`、`vault-share`、`vault-pull`、`wikiskill`。
  * **12 个稳定 CLI 入口**（统一退出码契约：`0` 成功合规、`1` 校验/Lint 失败、`2` 参数/IO/CAS 并发冲突）：`vault-init`、`vault-extract`、`vault-lint`、`vault-correct`、`vault-query`、`vault-graph`、`vault-sync-patterns`、`vault-sanitize-check`、`vault-analyze-trace`、`vault-wikiskill-eval`、`vault-hooks`、`kc-install-plugin`。
  * **3 个默认关闭（opt-in）的生命周期钩子（`hooks.json`）**：`vault-session-start`、`vault-stop-hook`（支持 `log.md` / `index.md` 的 OKF 感知合并变基）与 `wikiskill-error-recorder`（`PostToolUse` 捕获脱敏工具报错至 `$XDG_STATE_HOME/knowledge-compiler/logs/error_traces.jsonl`）。
  * **1 个跨平台 3D WebGL 侧栏工作台（`sidecars/vault_graph`，`127.0.0.1:8765`）**：零 CDN、支持 WebGL2/1 3D 轨道与单通道 Batched 2D 降级、PageRank 节点缩放、1-hop/2-hop BFS 聚光、CSP 安全内联 SVG Mermaid（`flowchart`/`sequenceDiagram`/`pie`）与 GFM 表格阅读器、懒加载 `/api/note` 与单文件离线 HTML 导出（`--export`）。
  * **参考基线库（`examples/starter-vault/`）**：21 篇概念笔记 / 32 个 Markdown 文件、434 条标准相对 `.md` 链接、0 条正文 wikilink、57 条 `x-kc-*` 认识论边、10 张内联 Mermaid 与 33 张 GFM 表格，通过官方 `open-knowledge-format` `validate.py --strict`（`0 errors, 0 warnings, 0 info`）。

---

## 📐 2. 核心机制一：OKF v0.3 开放知识格式与零库内索引污染

* **四层严格解耦**：不可变原始证据（`raw/` + SHA-256 去重缓存 `.ingest_cache.json` + 纯 Python stdlib OOXML `.pptx/.docx/.xlsx` 解包）→ 编译语义层（`wiki/sources/`、`wiki/entities/`、`wiki/concepts/`、`wiki/patterns/`、`wiki/synthesis/`）→ 渐进披露根锚点（`.` 束根的 `~500`-token `index.md` 声明 `okf_version: "0.3"`、无 frontmatter 的 `log.md` 与 `wiki/**/index.md` 子目录索引）。
* **可移植链接与 5 类认识论边**：一等支持 RFC 3986 `%20` 编码的相对 `.md` 链接（`vault-lint --fix --portable-links` 一键将 Obsidian `[[wikilinks]]` 转为 GitHub/Obsidian/通用消费者皆可直达的相对链接），并在 §4.1 命名空间下定义 5 类有向认识论边：`x-kc-corroborates`、`x-kc-complements`、`x-kc-extends`、`x-kc-contradicts`、`x-kc-supersedes`（外加 `status: deprecated` + `superseded_by` 边）。
* **信任新鲜度与 Fail-Closed 过时判定（§5.3 / §5.5）**：Agent 自动生成的笔记默认不写 `verified:`，直至人工批准（`vault-lint --approve-human`）；仅当 `verified[].at >= generated.at` 时才授予 `human-reviewed` 或 `machine-confirmed` 信任等级；无法解析的 `stale_after` 按过时处理（fail-closed）；`vault-lint --strict-drift` 还能检测综述漂移（`stale_syntheses`）。
* **零 `.sqlite` 库内污染**：`vault-query` 纯内存运行多字段 Okapi BM25（支持标识符拆分、CJK 二元组与 `--check-duplicate` 建前查重），不在 `$VAULT/` 内生成任何数据库或持久化搜索索引文件。

---

## ⚖️ 3. 核心机制二：三态事实纠偏扫描（`vault-correct`）

针对传统 Wiki “改一处、多处过时陈述残留”或“误改历史会议纪要”的痛点，实现 **[tri-state-fact-correction-sweep](../../concepts/behavioral-science/tri-state-fact-correction-sweep.md)**（Write-Correctness Laws）：
1. **默认只读预览（Plan-by-Default）**：未传 `--apply` 时严格 `dry_run: true` 输出统一 Diff，且强制显式提供 `--stale "<old>"`（杜绝启发式猜词改写）。
2. **三态分类**：`AUTHORITATIVE`（更新唯一权威概念/实体页）、`RESTATEMENT`（将其他活跃页面中的过时复述重构为指向权威页的链接）、`HISTORICAL`（`raw/`、`archive/`、`wiki/sources/`、带 `YYYY-MM-DD` 日期文件、`deprecated`/`superseded` 笔记与 `log.md` 历史条目逐字节零改动）。
3. **硬护栏与原子 CAS**：替换前自动遮罩 YAML frontmatter、代码块、行内代码与已有 `[[wikilinks]]`；硬排除 `GEMINI.md`、`AGENTS.md`、`CLAUDE.md`、任意位置 `SKILL.md`、`index.md`、`hooks.json`、`plugin.json` 与符号链接；写入前校验预读 **SHA-256 摘要**并通过 `temp + fsync + os.replace` 原子替换，遇并发修改立即以退出码 `2` 中止。

---

## 🔄 4. 核心机制三：WikiSkill 闭环与非对称回滚演进

落地 Google Research & Virginia Tech 论文 *WikiSkill*（Tang et al., 2026, `arXiv:2608.27454`），在 `v1.1.0` 升级为 `Stable`（详见 **[asymmetric-rollback-skill-evolution](../../concepts/behavioral-science/asymmetric-rollback-skill-evolution.md)**）：
* **三层关注点分离**：原始执行轨迹（`raw/` + `error_traces.jsonl`）↔ 持久诊断知识与负向知识账本（`wiki/patterns/` + `wiki/skill-impact.md`）↔ 可执行指令（`skills/*/SKILL.md`）。
* **非对称回滚不变量**：当候选补丁 $P_k$ 在离线确定性验证集上未提升得分（$\mathcal{R}(S_k) \le \mathcal{R}_{\text{best}}$）时，可执行 `SKILL.md` 立即回滚至 $S_{k-1}$，但 **Wiki 永不回滚**——被拒补丁、回归差值 $\Delta\mathcal{R}$ 与失败根因永久写入 `wiki/skill-impact.md`（SHA-256 CAS 保护），防止 Agent 陷入循环试错。
* **失败模式隔离不变量**：验证推演期间，推理智能体 $M_I$ 被严格隔离、不得直接读取 `wiki/patterns/`，避免其绕过有缺陷的 `SKILL.md` 而掩盖真实指令缺陷。
* **人工审批红线**：`analyze_trace.py`、`wikiskill_eval.py` 与任何钩子均禁止在无显式人工审阅下自动改写 `SKILL.md`、`AGENTS.md` 或 `GEMINI.md`。

---

## 🔒 5. 本地隐私离线证明与 Fail-Closed 联邦脱敏

* **可独立复现的断网证明**：内置发布门禁测试 `test_gate1_offline_plane1_socket_blocked`，通过 monkeypatch `socket.socket` 强制任何网络调用抛异常，覆盖验证 `vault-init`、`vault-lint`、`vault-query`、`vault-correct` 与 `vault-graph` 100% 离线运行。
* **运行态外置隔离**：所有可变钩子状态、脱敏错误轨迹与 Bearer Token 均写入 `$XDG_STATE_HOME/knowledge-compiler/` / `$PLUGIN_DATA`（权限 `0700`/`0600`），绝不污染仓库或 `$VAULT/`。
* **联邦模式共享（`vault-sync-patterns` + `vault-sanitize-check`）**：通过 `FederationProvider`（`LocalGitPatternProvider`）将通用概念/模式（`wiki/concepts/`、`wiki/patterns/`）推送至团队共享 Git 模式库（`--open-pr` 隔离 worktree PR），出站前由 fail-closed DLP 扫描门禁强制拦截私钥、本机路径与私有实体（`wiki/entities/`、`raw/`）。

*(Scope Note：本 L2 摘要基于 `README.md`、`STABILITY.md`、`plugin.json`、`hooks.json`、`rules/AGENTS.md` 及核心规范/协议文档提炼；130 个源码与测试文件的逐行实现细节不在本摘要展开。)*

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [open-knowledge-format](../../concepts/behavioral-science/open-knowledge-format.md) | [asymmetric-rollback-skill-evolution](../../concepts/behavioral-science/asymmetric-rollback-skill-evolution.md) | [tri-state-fact-correction-sweep](../../concepts/behavioral-science/tri-state-fact-correction-sweep.md) | [agent-memory](../../concepts/behavioral-science/agent-memory.md) | [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) | [context-engineering](../../concepts/behavioral-science/context-engineering.md)
> - **Entities**: [google](../../entities/projects/google.md) | [google-knowledge-compiler](../../entities/projects/google-knowledge-compiler.md) | [obsidian](../../entities/projects/obsidian.md) | [andrej-karpathy](../../entities/people/andrej-karpathy.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [compiled-wiki-tri-pole-architecture-synthesis](../../syntheses/behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)