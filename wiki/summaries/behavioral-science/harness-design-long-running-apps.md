---
title: "Harness design for long-running application development"
type: "summary"
tier: "L2"
origin: "ingest | raw/articles/2026/07/19/harness-design-long-running-apps.md"
author: "[[prithvi-rajasekaran]]"
published: 2026-07-19
updated_at: "2026-12-05"
tags:
  - "agent-harness"
  - "multi-agent-systems"
  - "long-running-tasks"
  - "context-reset"
  - "self-evaluation"
---

# Harness design for long-running application development

> [!NOTE]
> 本 L2 Summary 重编自 Anthropic Labs 成员 **[prithvi-rajasekaran](../../entities/people/prithvi-rajasekaran.md)** 的长程自治编码工程复盘。文章借镜 GAN 思想构建 **Planner → Generator ⇄ Evaluator（Playwright MCP）** 三智能体 **[agent-harness](../../concepts/behavioral-science/agent-harness.md)**，通过前端美学评测、RetroForge 2D 游戏编辑器（Opus 4.5）与浏览器 DAW 音乐工作站（Opus 4.6）三组数小时实测，揭示了 **Context Anxiety、[self-evaluation](../../concepts/behavioral-science/self-evaluation.md) 宽松偏差** 以及 **随模型跃迁持续剥离非承重脚手架（Scaffolding Scarcity）** 的核心工程律 [source: harness-design-long-running-apps | as-of: 2026-07-19]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（脚手架即“对模型短板的假设”，必须随新模型逐项压力测试剥离）**：Harness 中每个组件都编码了“当前模型独自做不到”的假设——Sonnet 4.5 因 **Context Anxiety** 必须用 **Context Reset**；Opus 4.5 消除焦虑从而去掉了 Reset，但仍需 Sprint 拆解；Opus 4.6 进一步去掉了 Sprint 拆解并实现单次 2+ 小时连续构建。简化必须**一次只拆一个组件**，切忌一步推倒导致无法识别承重件。
* **Atom 2（评估器分离不是自动去偏，而是让“严苛校准”变得可行）**：生成模型自评存在强烈的自我宽容偏差（把平庸输出夸得头头是道）；独立 Evaluator 默认同样偏宽容，但通过“读日志 → 定位与人类判断分歧 → Few-shot 评分细则校准”把独立评估器调教成怀疑论者，比让生成器自我批判可行得多。
* **Atom 3（独立 Evaluator 的 ROI 取决于任务是否落在“单模型可靠边界之外”）**：评估器不是静态的是/否开关——对 Opus 4.6 独自已能稳定完成的部分，Evaluator 变成多余开销；但对处于能力边缘的复杂交互（如 DAW 实时录音、时间轴拖拽与 EQ 曲线），QA 仍能精准拦下“仅展示无交互”的假实现。
* **Atom 4（高阶规划只锁交付物与视觉语言，不锁微观技术细节）**：Planner 将 1–4 句提示词扩写为宏大产品规格时，刻意回避细粒度代码实现指令（防止早期规划错误向下游级联放大），转而靠 Generator 与 Evaluator 在写代码前通过文件协商 **Sprint Contract** 将用户故事桥接为可测断言。
* **Atom 5（主观审美可通过原则权重转化为可迭代梯度，但迭代呈非单调性）**：将前端评判拆为 *Design Quality*、*Originality*（显式惩罚紫渐变+白卡片等 AI slop）、*Craft*、*Functionality* 四维并重权前两项，配合 Playwright 实操 5–15 轮（最长 4 小时），能触发从暗色着陆页跃迁至 3D CSS 透视画廊的创意突破；但质量并非严格线性上升，常出现中间轮次优于末轮，且措辞（如 “museum quality”）会隐性收敛风格。

---

## 🏗️ 1. 两大朴素失败模式与三智能体架构

* **失败模式一 · Context Anxiety**：窗口渐满时，模型会提前草率收尾或留下空桩（Stub）。**Compaction** 原地摘要保留连续性但无法清零焦虑；**Context Reset** 彻底清空窗口并交接结构化 Hand-off 工件，成本是编排复杂度与 token 开销（Sonnet 4.5 必需，Opus 4.5 起可移除）。
* **失败模式二 · Self-Evaluation Leniency**：模型自评普遍高估，尤其在缺乏二进制测试的 UI/产品体验维度。
* **三智能体协同流（基于文件通信 + Claude Agent SDK）**：
  1. **Planner**：将 1–4 句需求扩写为完整产品规格、视觉语言（接入 `frontend-design` skill）并主动融入 AI 交互功能。
  2. **Generator**：按功能推进（React + Vite + FastAPI + SQLite/PostgreSQL + Git），写代码前与 Evaluator 协商 **Sprint Contract**（V1）或在 V2 连续构建。
  3. **Evaluator**：挂接 **Playwright MCP** 像真实用户一样点击 UI、测 API 与数据库状态，任一维度低于硬阈值即打回并输出具体行级/路由级缺陷报告。

---

## 📊 2. 实证对照与成本拆解

### 实验 A：RetroForge 2D 复古游戏制作器（Opus 4.5，V1 完整 Harness vs Solo）

| 方案 | 耗时 | 成本 | 核心产出与质量差异 |
| :--- | :---: | :---: | :--- |
| **Solo 单智能体** | `20 min` | `\$9` | 固定高度面板浪费视口、工作流无引导、**试玩模式彻底瘫痪**（实体定义与游戏运行时接线断裂） |
| **Full Harness (V1)** | `6 hr` | `\$200` | 扩写为 `16` 功能 / `10` Sprint（仅 Sprint 3 就有 `27` 条合同断言），完整画布+动画+音效+内置 Claude 生成器、**核心试玩可运行**；Evaluator 精准抓出 `fillRectangle` 未绑定 `mouseUp`、`LevelEditor.tsx:892` 删除守卫条件缺漏、FastAPI `PUT /frames/reorder` 被 `/{frame_id}` 路由遮蔽返回 `422` 等深层 Bug |

### 实验 B：浏览器 Web Audio API DAW 音乐工作站（Opus 4.6，V2 简化 Harness——移除 Sprint）

| 阶段 | 耗时 | 成本 | 关键观察 |
| :--- | :---: | :---: | :--- |
| **Planner** | `4.7 min` | `\$0.46` | 极低成本建立宏大规格，防止 Generator 缩水范围 |
| **Build (R1 / R2 / R3)** | `2h 7m` / `1h 2m` / `10.9m` | `\$71.08` / `\$36.89` / `\$5.88` | 移除 Sprint 后连续运行 >2 小时保持连贯 |
| **QA (R1 / R2 / R3)** | `8.8m` / `6.8m` / `9.6m` | `\$3.24` / `\$3.09` / `\$4.06` | R1 拦截“仅展示无交互”时间轴与乐器面板；R2 拦截假录音按钮、缺缩放/切割与纯滑块无 EQ 曲线；**感知盲区**：Claude 无法实际听见音频，削弱音乐品味闭环 |
| **Total V2 Harness** | **`3 hr 50 min`** | **`\$124.70`** | 具备可用编曲视图、混音台、走带控制与内置 Agent 编曲工具调用 |

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-harness](../../concepts/behavioral-science/agent-harness.md) | [self-evaluation](../../concepts/behavioral-science/self-evaluation.md) | [context-rot](../../concepts/behavioral-science/context-rot.md) | [compaction](../../concepts/behavioral-science/compaction.md) | [structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md) | [react-agent-architecture](../../concepts/behavioral-science/react-agent-architecture.md)
> - **Entities**: [prithvi-rajasekaran](../../entities/people/prithvi-rajasekaran.md) | [anthropic](../../entities/projects/anthropic.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [agent-fundamentals-training](../../syntheses/behavioral-science/agent-fundamentals-training.md)