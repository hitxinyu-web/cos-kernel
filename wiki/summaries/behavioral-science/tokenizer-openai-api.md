---
title: "Tokenizer - OpenAI API"
type: "summary"
tier: "L2"
origin: "ingest | raw/clippings/2026/07/18/tokenizer-openai-api.md"
author: "[[openai]]"
published: 2026-07-18
updated_at: "2026-12-05"
tags:
  - "tokenizer"
  - "tokenization"
  - "openai"
---

# Tokenizer - OpenAI API

> [!NOTE]
> 本 L2 Summary 精炼自 **[openai](../../entities/projects/openai.md)** 在线交互式分词工具页（`platform.openai.com/tokenizer`），用于可视化文本切分并换算不同代际 GPT 模型的 Token 与字符数 [source: tokenizer-openai-api | as-of: 2026-07-18]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（分词器随模型代际分档，不可混用旧版估算新版）**：页面将交互式词表切分为三代选择项——`GPT-5.x & O1/3`、`GPT-4 & GPT-3.5 (legacy)` 与 `GPT-3 (legacy)`。
* **Atom 2（通用英文经验换算）**：常见英文文本约 `1 token ≈ 4 字符 ≈ 3/4 词`（`100 tokens ≈ 75 词`）。
* **Atom 3（双语种程序化计数入口）**：Python 生态使用官方 **[tiktoken](../../concepts/behavioral-science/tiktoken.md)**；JavaScript 生态可使用社区维护的 `@dbdq/tiktoken`。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [tokens](../../concepts/behavioral-science/tokens.md) | [tokenization](../../concepts/behavioral-science/tokenization.md) | [tiktoken](../../concepts/behavioral-science/tiktoken.md)
> - **Entities**: [openai](../../entities/projects/openai.md)