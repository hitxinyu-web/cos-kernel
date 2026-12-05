# 🧬 Heart Universe Cognitive OS (v2.1 · Public Edition)

> **Carbon-Silicon Co-Adaptive Cognitive Operating System** — 将 **CLS 互补学习系统（Neocortex × Hippocampus）**、**钱学森思维与系统科学（HWME 综合集成）** 与 **编译型 LLM-Wiki** 融合为一套纯文件、零依赖、可审计的个人/人机认知操作系统。

🌐 **GitHub Pages 在线可视化门户**：[`https://hitxinyu-web.github.io/cos-kernel/`](https://hitxinyu-web.github.io/cos-kernel/)（开启 GitHub Pages 后零构建即刻生效）  
🗺️ **全库知识导航**：[wiki/index.md](wiki/index.md) · 📜 **系统宪法**：[GEMINI.md](GEMINI.md) · 🔥 **热记忆**：[wiki/memory-hot.md](wiki/memory-hot.md)

---

## 🏗️ 系统架构（CLS 双记忆 × 7 阶段代谢闭环）

```mermaid
flowchart LR
    RAW["raw/axioms & sources<br/>不可变真值源"] -->|/wiki-pre-ingest & /wiki-ingest| L2["wiki/summaries/ (L2)<br/>单源原子摘要"]
    L2 -->|/wiki-dream 双引擎重放| L3["wiki/syntheses/ (L3)<br/>跨源综合洞察"]
    L2 --> L1["wiki/concepts & entities (L1)<br/>原子概念与实体网络"]
    L3 --> AUD["Visual Ingest Auditor v4.0<br/>碳基视觉审阅与物理落锁"]
    L3 -->|/wiki-visual| VIS["visuals/<br/>零依赖 HTML Neural Artifacts"]
    L3 -->|/wiki-socratic| SOC["启发式导师在线重放<br/>Aporia → Anamnesis"]
    L1 --> LINT["/wiki-lint (23 项免疫体检)<br/>lint.py + fact_sweep.py"]
```

## 📊 公开知识图谱规模（纯认知 OS 自举内核）

本公开版通过 **单向编译导出 + Fail-Closed DLP 门禁** 从私有主库脱敏投影而来：内部保持裸 `[[slug]]` 低摩擦写作，外部边界确定性编译为 **RFC 3986 相对 `.md` 链接**，同时兼容 GitHub 网页直点与 Obsidian 本地漫游。

- **L3 跨源综合综述**：21 篇（认知心理×神经科学、CLS 演化、编译型 LLM-Wiki 三极碰撞、钱学森 HWME、碳硅协同治理、历史 Dream 报告）
- **L2 学术原典摘要**：58 篇（Miller、Cowan、Baddeley、Kahneman、Posner、Friston、Sweller、Maguire、Bret Victor、McClelland、Karpathy、Anthropic、Google Knowledge Compiler、钱学森等）
- **L1 原子概念与实体**：151 个概念 + 51 个实体
- **Agent 技能与工具链**：7 套完整 Skill（`.agents/skills/wiki-*`）+ 23 项零依赖免疫校验脚本 `lint.py` + 三态 CAS 事实纠偏 `fact_sweep.py`

## 🎨 在线交互式视觉画廊（GitHub Pages）

| 视觉产物 | 主题说明 | 在线入口 |
| :--- | :--- | :--- |
| **Visual Ingest Auditor v4.0 · 交互式拓扑审计舱** | 零 CDN Oklab 纸感视觉审计舱 · 交互式拓扑网络与 Markdown 实时漫游 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/ingest-auditor/index.html) |
| **认知心理学 × 神经科学 × OS 交互实验室** | 工作记忆瓶颈、CLS 双系统重放与碳硅 OS 架构映射交互实验室 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/noetic-science/2026/12/05/cognitive-os-neuroscience-learning-lab.html) |
| **Anthropic vs. Heart Universe A3 架构碰撞** | 编译型知识库架构对比与碳硅共生设计权衡交互全景 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/behavioral-science/2026/11/22/anthropic-vs-heart-universe-a3-collision.html) |
| **Agent 基础不变原理交互课件** | Token、Attention、Context Rot、Loop 与 Harness 交互式教学课件 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html) |
| **《认知助产》v2 交互式演示课件** | 启发式导师、Aporia 诱导与苏格拉底认知助产交互演示 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/showcases/cognitive-midwifery-slides/index.html) |
| **钱学森思维科学与 HWME 交互课件** | 开放复杂巨系统、从定性到定量综合集成法与人机研讨厅课件 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/noetic-science/2026/05/20/qian-xuesen-noetic-slides/index.html) |
| **钱学森思维科学深度学术长报告** | 钱学森思维科学与总体设计部思想深度学术长报告 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/noetic-science/2026/05/20/qian-xuesen-academic-report/index.html) |
| **Heart Universe Cognitive OS 系统全景概览** | 碳硅双脑认知操作系统架构与 7 阶段代谢闭环全景展示 | [在线体验](https://hitxinyu-web.github.io/cos-kernel/visuals/showcases/heart-universe-wiki-system-overview.html) |

## ⚡ 3 分钟本地启动

所有工具链均为 **Python 3 标准库零依赖**：

```bash
# 1. 克隆仓库
git clone https://github.com/hitxinyu-web/cos-kernel.git
cd cos-kernel

# 2. 运行 23 项知识库免疫体检
python3 .agents/skills/wiki-lint/scripts/lint.py

# 3. 启动本地 Visual Ingest Auditor v4.0（默认 127.0.0.1:8420）
python3 .agents/skills/wiki-audit/audit-engine.py --no-open
# 浏览器打开 http://127.0.0.1:8420/visuals/ingest-auditor/index.html
```

### 🔌 多知识卷驱动模式（Kernel × External Vaults）

本仓库作为独立 **Cognitive OS 内核**，可通过 `bin/cos.py` 直接驱动任意外部公开或私有知识卷（知识卷本身无需拷贝任何脚本）：

```bash
# 初始化一个干净的外部知识卷（public 或 private）
python3 bin/cos.py init-vault ../my-public-wiki --name "My Public Knowledge Vault" --visibility public

# 对外部知识卷执行 23 项免疫体检
python3 bin/cos.py lint --vault ../my-public-wiki

# 对外部知识卷启动 Visual Ingest Auditor v4.0 视觉审计舱
python3 bin/cos.py audit --vault ../my-public-wiki --no-open

# 一键为外部知识卷编译独立 GitHub Pages（含门户、实时 wiki.html 阅读器与静态拓扑舱）
python3 bin/cos.py build-pages --vault ../cos-public-wiki

# 生成 / 校验 Google Drive (COS-RAW) 三级确权哈希账本 raw-manifest.json
python3 bin/cos.py raw-index --vault .
python3 bin/cos.py raw-index --vault . --verify

# 规划并打包 NotebookLM (COS:*) 双槽合集包（供 notebooklm-mcp 同步）
python3 bin/cos.py nlm-plan --vault .
python3 bin/cos.py nlm-pack --vault .
```

### 🌐 四层生态底座（统一 `cos-*` / `COS-*` / `COS:` 命名）
* **Layer 0 · Local `raw/`**：第一真值源，密钥凭证（`.env`/`*.key`/`*.pem`）永不离机
* **Layer 1 · Google Drive (`COS-RAW/`)**：双向无损原典云备，按 `COS-<VAULT>-PUBLIC` 与 `COS-<VAULT>-PRIVATE` 严格确权
* **Layer 2 · GitHub (`cos-kernel` / `cos-public-wiki` / `cos-private-wiki`)**：轻量纯文本编译知识图谱 + 零外部向量依赖（纯 Python 3 标准库，无需 `qmd`）
* **Layer 3 · Google NotebookLM (`COS:OS` / `COS:PUB` / `COS:PRIV`)**：经 `notebooklm-mcp` 同步的可重建多模态推理与播客缓存层

### 开启 GitHub Pages（零构建）
1. 将本仓库推送至 GitHub Public 仓库；
2. 进入 `Settings → Pages → Build and deployment`；
3. Source 选择 **`Deploy from a branch`**，分支选 **`main`**，目录选 **`/ (root)`**，点击 Save；
4. 仓库根目录已预置 `.nojekyll` 与门户首页 `index.html`，约 30 秒后即可通过 `https://hitxinyu-web.github.io/cos-kernel/` 访问完整交互式门户与拓扑舱。

## 📂 目录结构

```text
.
├── GEMINI.md                     # Cognitive OS v2.1 宪法图式与注入热记忆
├── index.html                    # GitHub Pages 零依赖门户首页
├── .nojekyll                     # 启用 GitHub Pages 原生静态托管
├── .agents/skills/               # 7 阶段认知代谢 Skill 与零依赖 Python 工具链
├── raw/axioms/                   # 系统原创公理与协议原典
├── visuals/                      # Visual Ingest Auditor v4.0 + 交互式 HTML Neural Artifacts
└── wiki/
    ├── index.md                  # 战略看板与速查导航（前 60 行）
    ├── memory-hot.md             # 热记忆与已验证规则
    ├── hippocampus-buffer.md     # 弱信号孵化舱
    ├── escalations.md            # 跨信源冲突登记簿
    ├── log.md                    # 时间日志
    ├── concepts/                 # L1 原子概念
    ├── entities/                 # L1 人物 / 项目 / 智能体实体
    ├── summaries/                # L2 单源学术与工程摘要
    └── syntheses/                # L3 跨源综合集成综述
```

## 📜 开源协议（双协议）

- **代码、Skills、脚本与 HTML 交互视觉**（`.agents/`、`visuals/`、`index.html`）：[MIT License](LICENSE)
- **Wiki 知识综合内容与公理原典**（`wiki/`、`GEMINI.md`、`raw/axioms/`）：[CC BY-NC-SA 4.0](LICENSE)
