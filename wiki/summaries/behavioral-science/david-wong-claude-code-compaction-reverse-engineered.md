---
title: "David Wong: Reverse-Engineering Claude Code's Compaction"
type: "summary"
tier: "L2"
origin: "ingest | raw/clippings/2026/04/01/david-wong-claude-code-compaction-reverse-engineered.md"
author: "[[david-wong]]"
published: 2026-04-01
updated_at: "2026-12-05"
tags:
  - "claude-code"
  - "compaction"
  - "context-management"
  - "caching-optimization"
---

# David Wong: Reverse-Engineering Claude Code's Compaction

> [!NOTE]
> 本 L2 Summary 重编自开发者 **[david-wong](../../entities/people/david-wong.md)** 对 **[claude-code](../../entities/projects/claude-code.md)** 上下文 **[compaction](../../concepts/behavioral-science/compaction.md)** 机制的逆向拆解线程。文章揭示了触发阈值、为什么不能用“对话内联总结”抄近路、分叉 Agent（Forked Agent）前缀缓存命中的隐蔽约束，以及破坏性状态重建与微压缩策略 [source: david-wong-claude-code-compaction-reverse-engineered | as-of: 2026-04-01]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（压缩触发预留 ~33K 安全垫，无法靠内联对话抄近路）**：自动压缩在 $\approx \text{Context Window} - 33\text{K}$ 触发（200K 模型约 `167K` tokens，亦可手动 `/compact`）。不能直接在主对话末尾追加“请总结”原因有三：① 触发时窗口已触顶，装不下追加指令与最高 `17K` 输出；② 摘要必须以 **User 消息**（续接上下文）而非伪造 Assistant 发言注入；③ 压缩后必须执行全套磁盘状态重建而非单纯文本生成。
* **Atom 2（分叉 Agent 共享前缀命中缓存，但严禁改动 `maxOutputTokens`）**：主路径派生独立的 Forked Agent，复刻完全相同的 System Prompt、工具定义与历史前缀以命中 Prompt Cache；但**不能设置 `maxOutputTokens`**，因为改变输出上限会牵动 Thinking Budget 计算并导致缓存 Key 失配（只能沿用模型默认最大输出）。
* **Atom 3（高质量压缩必然偏慢，本质受限于长输出解码与草稿翻倍）**：总结请求先要求生成 `<analysis>` 思考草稿（随后丢弃，但输出量翻倍），再输出 9 段式 `<summary>`（最高 `17K` tokens）；即使输入命中缓存，生成 `5–17K` token 仍需 **`5–10+ 秒`**，长到必须每 **`30 秒`** 发送 WebSocket Keep-Alive 保活。
* **Atom 4（全量压缩是“清空 + 全量状态重建”，而非文本截断）**：收到摘要后彻底销毁原对话历史，按序重建：`* compacted` 标记 → User 角色摘要 → 从磁盘重读**最多 5 个近期文件** → 重新注入 `CLAUDE.md`、Plan 状态、Skill 上下文与异步 Agent 状态。
* **Atom 5（用 Microcompaction 与 Session Memory 推迟昂贵的全量压缩）**：日常通过 API `cache_edit` 静默清理旧工具结果，或在会话空闲 **`>60 分钟`**（缓存本已转冷）时清理工具内容；较新的 Session Memory 混合路径则只压缩更早消息而原样保留最近对话，减少边界信息丢失。

---

## ⚙️ 1. 结构化 9 段式摘要与重建流
```
Context ≈ Window - 33K (e.g. 167K/200K)
   │
   ▼ Forked Agent (同 System/Tools/Prefix，不设 maxOutputTokens 保缓存命中；去除图片)
[ <analysis> 草稿 (丢弃) + 9-section <summary> (≤17K tokens) ]
   │  涵盖：用户意图、技术概念、触及文件、遇到的报错、用户消息、待办任务、当前工作、下一步
   ▼ 销毁旧对话 & 重建
[ "* compacted" + User摘要 + 磁盘重读≤5文件 + CLAUDE.md/Plan/Skill/Async Agent 状态 ]
```

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [compaction](../../concepts/behavioral-science/compaction.md) | [context-engineering](../../concepts/behavioral-science/context-engineering.md) | [attention-budget](../../concepts/behavioral-science/attention-budget.md) | [context-rot](../../concepts/behavioral-science/context-rot.md) | [structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md) | [react-agent-architecture](../../concepts/behavioral-science/react-agent-architecture.md)
> - **Entities**: [david-wong](../../entities/people/david-wong.md) | [anthropic](../../entities/projects/anthropic.md) | [claude-code](../../entities/projects/claude-code.md)