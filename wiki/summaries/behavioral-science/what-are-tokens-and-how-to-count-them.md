---
title: "What are tokens and how to count them?"
type: "summary"
tier: "L2"
origin: "ingest | raw/clippings/2026/07/18/what-are-tokens-and-how-to-count-them.md"
author: "[[openai]]"
published: 2026-07-18
updated_at: "2026-12-05"
tags:
  - "tokens"
  - "tokenization"
  - "tiktoken"
  - "openai"
---

# What are tokens and how to count them?

> [!NOTE]
> 本 L2 Summary 重编自 **[openai](../../entities/projects/openai.md)** 官方帮助文档，系统说明了 **[tokens](../../concepts/behavioral-science/tokens.md)** 与 **[tokenization](../../concepts/behavioral-science/tokenization.md)** 的分段规则、英文换算经验值、大小写与前导空格对 Token ID 的决定性影响、API 四类计量分类及 **[tiktoken](../../concepts/behavioral-science/tiktoken.md)** 编程计数接口 [source: what-are-tokens-and-how-to-count-them | as-of: 2026-07-18]。

---

## ⚛️ 核心预测原子（Predictive Atoms）

* **Atom 1（词表 ID 编号与语料出现频率负相关，且空格与大小写直接改变 Token ID）**：高频稳定符号分配更低编号（如句号 `.` 在不同句位恒为 `13`）；同一单词因位置与大小写被切为完全不同的 ID——句中小写 `' red'`（`2266`）、句中首字母大写 `' Red'`（`2297`，图注示例为 `2296`）、句首无前导空格 `'Red'`（`7738`）。
* **Atom 2（英文 Token 换算经验值不可跨语种硬套，精确计数必须用目标模型编码器）**：英文常见经验为 `1 token ≈ 4 字符 ≈ 0.75 词`（`100 tokens ≈ 75 词`、`1–2 句 ≈ 30 tokens`、`1 段 ≈ 100 tokens`、`~1,500 词 ≈ 2,048 tokens`；OpenAI 宪章 `476` tokens、美国独立宣言 `1,695` tokens），但不同模型编码各异，工程预算应以 `tiktoken.encoding_for_model(model)` 为准。
* **Atom 3（API 计量拆分为四类，模型上限按输入+输出合算）**：账单与元数据分别追踪 **Input、Output、Cached（复用降价）、Reasoning（内部思考步）** 四类 Token；当合并长度超限时只能通过精简提示、分块（Chunking）或前置摘要规避。

---

## 🛠️ 关键参考与工具接口

* **交互式检查**：OpenAI 在线 Tokenizer 工具（可视化颜色分词与整数 ID）。
* **程序化计数**：高速 BPE 分词库 **[tiktoken](../../concepts/behavioral-science/tiktoken.md)**（`tiktoken.encoding_for_model(model)`）。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [tokens](../../concepts/behavioral-science/tokens.md) | [tokenization](../../concepts/behavioral-science/tokenization.md) | [tiktoken](../../concepts/behavioral-science/tiktoken.md)
> - **Entities**: [openai](../../entities/projects/openai.md)