---
title: "Context Engineering"
type: "concept"
tier: "L1"
tags:
  - context-curation
  - optimization
  - behavioral-science
origin: "ingest | raw/clippings/2026/07/18/effective-context-engineering-for-ai-agents.md"
---

# Context Engineering

> [!VISUAL] 🌐 [Agent Fundamentals Training · Context Engineering](../../../visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html)

> [!NOTE]
> **Context Engineering** is the practice of designing, curating, and dynamically managing the complete set of tokens supplied to a foundation model during a single turn of inference. It encompasses instructions (prompts), tool definitions, memory files, conversation logs, and fetched documents to optimize model generation under a finite **[attention-budget](attention-budget.md)**.

## ⚖️ Prompt Engineering vs. Context Engineering

| Dimension | Prompt Engineering | Context Engineering |
| --- | --- | --- |
| **Primary Focus** | Optimizing instructions (words, formats, guidelines). | Curating the entire active token set (state + tools + memory). |
| **Operational State** | Static (defined beforehand in system configs). | Dynamic (calculated/pruned at each step of an execution loop). |
| **Ecosystem Role** | Single-turn classification or generation tasks. | Multi-turn, long-horizon autonomous agents. |

## 🏗️ Core Pillars of Context Architecture

Effective context engineering relies on tightening and optimizing each token source:

### 1. Instruction Altitude (System Prompts)
Prompts must be written at the correct heuristic altitude—detailed enough to enforce bounds but flexible enough to let the LLM adapt, avoiding brittle if-else code blocks in prose.

### 2. High-Signal Tools
Defining minimal, non-overlapping tools with descriptive parameter schemas. Bloated tool sets increase the token load and create selection ambiguity for the agent.

### 3. Canonical Few-Shot Examples
Curating a diverse, canonical set of examples that capture expected behaviors, rather than listing every historic edge case.

### 4. Dynamic "Just in Time" Retrieval
Moving away from dumping large static documents upfront. Instead, agents use tools to explore references dynamically (progressive disclosure), maintaining only relevant chunks in active memory.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [attention-budget](attention-budget.md) | [context-rot](context-rot.md) | [compaction](compaction.md) | [structured-note-taking](structured-note-taking.md) | [retrieval-augmented-generation](retrieval-augmented-generation.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [openai](../../entities/projects/openai.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)