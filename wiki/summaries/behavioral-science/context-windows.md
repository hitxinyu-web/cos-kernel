---
title: "Context windows"
type: "summary"
tier: "L2"
origin: "ingest | raw/clippings/2026/07/18/context-windows.md"
author: "[[anthropic]]"
published: 2026-07-18
updated_at: "2026-12-05"
tags:
  - "context-window"
  - "extended-thinking"
  - "tool-use"
  - "token-budget"
---

# Context windows

> [!NOTE]
> 本 L2 Summary 重编自 **[anthropic](../../entities/projects/anthropic.md)** Claude API 官方上下文窗口规格文档。文章系统界定了上下文窗口的计费与占位规则、各代 Claude 模型 1M/200K 容量与多模态上限、**[extended-thinking](../../concepts/behavioral-science/extended-thinking.md)** 在多轮与工具调用下的保留/剥离及加密签名约束、**[context-awareness](../../concepts/behavioral-science/context-awareness.md)** 预算注入机制，以及服务端压缩与溢出停机行为 [source: context-windows | as-of: 2026-07-18]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（Prompt Caching 只降价，不省窗口占位）**：`input_tokens`、`cache_read_input_tokens`、`cache_creation_input_tokens` 与本轮输出（含思考 Token）**全部计入上下文窗口上限**；缓存前缀改变的是账单成本，而非可用工作记忆容量。
* **Atom 2（思考块在多轮中的保留策略按模型代际分化，工具回路必须原样回传加密签名）**：Opus 4.5+、Sonnet 4.6+、Fable 5、Mythos 5 默认保留历史思考块（后续按输入计费）；更早 Opus/Sonnet 与全部 Haiku 默认自动剥离。但在**工具调用回路**内，客户端必须将附带加密签名的完整未修改思考块随 `tool_result` 一并回传，篡改即触发 API 校验错误。
* **Atom 3（上下文感知标签从隐式注入演进为显式 Task Budgets）**：Sonnet 5/4.6/4.5 与 Haiku 4.5 由 API 自动注入 `<budget:token_budget>` 及每次工具调用后的 `<system_warning>Token usage: ...</system_warning>`；但更新一代（Opus 4.7+、Fable 5、Mythos 5）不再注入这些标签，改用显式 **Task Budgets (Beta)** 控制预算。
* **Atom 4（Claude 4.5+ 允许输入+`max_tokens` 软超窗，真正撞墙才以新 `stop_reason` 优雅截断）**：若仅输入本身超窗，全系均返回 HTTP `400 invalid_request_error`；但 Claude 4.5+ 当 `input + max_tokens > window` 时仍接受请求，仅在生成确实触顶时返回 `stop_reason: "model_context_window_exceeded"`（旧模型需加 `model-context-window-exceeded-2025-08-26` beta header）。
* **Atom 5（服务端 Compaction + Context Editing + Tool Search 构成三层窗口减压阀）**：常规长会话首选服务端自动 **[compaction](../../concepts/behavioral-science/compaction.md)**；细粒度治理用 Context Editing（Tool Result Clearing / Thinking Block Clearing）；工具定义过大时用 Tool Search Tool 延迟加载。

---

## 📊 1. 模型上下文与多模态容量规格

| 模型家族 | 上下文窗口 | 单次输出上限 / 备注 | 单请求图像或 PDF 页上限 |
| :--- | :---: | :--- | :---: |
| **Claude Fable 5 / Mythos 5** | **`1M` tokens** | **`128k` `max_tokens`**；1M 为默认标准定价（无需 beta header） | **`600`** 页/张 |
| **Claude Opus 4.8 / 4.7 / 4.6 · Sonnet 5 / 4.6 · Mythos Preview** | **`1M` tokens** | 标准输出上限；1M 为默认标准定价 | **`600`** 页/张 |
| **Claude Sonnet 4.5 / Haiku 4.5 等其他模型** | `200k` tokens | 标准输出上限；注意大文件可能先撞 Request Size Limit | `100` 页/张 |

---

## 🧠 2. Extended Thinking × Tool Use 多轮生命周期

1. **Turn 1（发起工具调用）**：输入工具定义+用户消息；输出思考块（含加密签名）+ 文本 + `tool_use`（全部计入窗口并按输出计费）。
2. **Turn 2（回传工具结果）**：必须附带完整未修改的 Turn 1 思考块与 `tool_result`；模型默认直接输出文本总结（除非开启 **Interleaved Thinking**——自适应思考模型默认开启，Opus 4.5 / Sonnet 4.5 及更早 Claude 4 需 beta header `interleaved-thinking-2025-05-14`）。
3. **Turn 3（新用户轮次）**：该工具循环已完成，自动剥离型模型丢弃旧思考块释放空间，保留型模型可由客户端主动清理或使用 Thinking Block Clearing。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [context-awareness](../../concepts/behavioral-science/context-awareness.md) | [extended-thinking](../../concepts/behavioral-science/extended-thinking.md) | [context-rot](../../concepts/behavioral-science/context-rot.md) | [compaction](../../concepts/behavioral-science/compaction.md) | [attention-budget](../../concepts/behavioral-science/attention-budget.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md)