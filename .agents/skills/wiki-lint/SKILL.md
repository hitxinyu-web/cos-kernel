---
name: wiki-lint
description: Phase 5 (Immune Audit). System Health Check to audit broken links, orphans, structural inconsistencies, injection budget, and schema drift.
---

# 🔍 /wiki-lint

**Phase: Immune Audit (免疫审计)**. 零外部依赖的 23 项免疫体检引擎（`lint.py`）+ 三态原子事实纠偏扫描器（`fact_sweep.py`），确保知识图谱、注入预算、信任新鲜度与宪法哈希锁的代谢健康。

## 🛠️ Usage

```bash
# 标准体检（默认只要跑完即返回退出码 0）
python3 .agents/skills/wiki-lint/scripts/lint.py

# 兼容旧版 L2 预测原子深度检查 + 输出 Markdown 报告到 wiki/maintenance/YYYY/MM/
python3 .agents/skills/wiki-lint/scripts/lint.py --deep --report

# 机器可读 JSON / 严格模式（存在 error 级发现时非 0 退出）
python3 .agents/skills/wiki-lint/scripts/lint.py --json
python3 .agents/skills/wiki-lint/scripts/lint.py --strict

# 碳基批准 GEMINI.md 修改后更新宪法哈希锁
python3 .agents/skills/wiki-lint/scripts/lint.py --lock-schema

# 三态事实纠偏扫描（默认只读 Plan-by-Default，加 --apply 才执行 SHA-256 原子 CAS 写入）
python3 .agents/skills/wiki-lint/scripts/fact_sweep.py \
  --stale "旧事实文本" \
  --new "新事实文本" \
  --authoritative <canonical-slug> \
  --diff
```

## 📋 23 项免疫检查清单

* **旧版保留（4 项）**：`missing_frontmatter`（排除 `GEMINI.md`）、`dangling_links`、`orphans`（排除 `index` 与 `maintenance/`）、`non_atomic_l2`（`--deep`，未传 `--deep` 时显示 `SKIP`）。
* **Anthropic 继承（9 项）**：`path_links`、`bad_slugs`、`name_mismatch`、`split_aliases`、`shared_aliases`、`stubs`、`not_indexed`（限 `syntheses/`、`concepts/`、`entities/`）、`indexed_missing`、`oversized`（>20 KB / >100 KB / >8,000 字符缺 `## Current picture`）。
* **Cognitive OS v2.0–v2.1（10 项）**：
  * `borges_ratio`（全库 `wiki/ ÷ raw/` 主指标 + L2 ≥4 KB 分位数）
  * `injection_budget`（`GEMINI.md` 展开 `@include` 后总字节 ≤24,000 B 报错 / ≤16,384 B 告警，`GEMINI.md` ≤10,240 B，`memory-hot.md` ≤80 行 / ≤6,144 B）
  * `missing_origin`、`open_conflicts`（并核对是否在 `escalations.md` 登记）
  * `schema_drift`（sha256 对照 `wiki/maintenance/schema.lock`）、`root_whitelist`（5 个合法根文件）
  * `hot_provenance`（热层每条需含 `[[link]]` 与 `verified: YYYY-MM-DD`）
  * `duplicate_stems`（error 级，检测 `wiki/` 非 `maintenance/` 目录下的重名 slug，保证裸 `[[slug]]` 全局无歧义）
  * `verification_currency`（warn 级，Check #22：若声明 `verified_at` 与 `updated_at`/`generated_at`，校验 `verified_at >= max(updated_at, generated_at)`，并对无法解析的时间戳及过期 `stale_after` 执行 fail-closed 告警）
  * `stale_syntheses`（info 级，Check #23：基于批量 `git log` / 脏文件 mtime 对比 L3 综述与其引用的 L2 摘要更新时间，自动产出 `/wiki-dream` Stage 0.5 向后校验候选队列）

## ⚖️ 三态事实纠偏与负向知识账本

* **`fact_sweep.py`（三态分类 + SHA-256 CAS）**：
  * `AUTHORITATIVE`：更新指定规范页（可选 `--stamp-updated` 刷新 `updated_at`）；
  * `RESTATEMENT`：默认将其他活跃页中的过时复述重构为 `[[<authoritative-slug>]]`（防多处漂移）；
  * `HISTORICAL`：`raw/`、`wiki/log.md`、`wiki/maintenance/`、`wiki/summaries/`、含日期后缀文件及 `deprecated`/`superseded`/`archived` 节点逐字节零改动；
  * `EXCLUDED`：`GEMINI.md`、`AGENTS.md`、`CLAUDE.md`、`SKILL.md`、`index.md`、`hooks.json`、`plugin.json`、`.agents/`、`visuals/` 与符号链接硬排除；
  * 退出码契约：`0` 成功、`1` 护栏校验失败、`2` IO 或 SHA-256 并发修改冲突中止。
* **负向知识技能账本**：`wiki/maintenance/skill-impact.md` 记录 `.agents/skills/`、脚本或宪法提案的失败/驳回边界，遵循非对称回滚原则（代码回滚、账本永不回滚）。

> [!NOTE]
> 首次运行结果作为全库健康基线记录，不要求立即清零存量历史告警；新增/修改的节点应保证不引入新 error。
