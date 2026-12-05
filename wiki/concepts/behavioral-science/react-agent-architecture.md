---
title: "ReAct Agent Architecture"
type: "concept"
tier: "L1"
tags:
  - deep-learning
  - neural-networks
  - agentic-systems
origin: "ingest | raw/papers/2022/10/06/react-synergizing-reasoning-and-acting.md"
---

# ReAct Agent Architecture

> [!VISUAL] 🌐 [Agent Fundamentals Training · ReAct Lab](../../../visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html)

> [!NOTE]
> The **ReAct** (Reasoning + Acting) Agent Architecture is an interaction paradigm that enables large language models to generate both verbal reasoning traces and task-specific actions in an interleaved manner. This creates a closed-loop system where reasoning guides action plans, and action-derived observations ground and refine the reasoning.

## Core Conceptual Model

Traditional agent architectures separate reasoning (thinking about a task in a closed loop) from acting (predicting and executing environment actions). ReAct unifies them by expanding the agent's action space to include a language thought space $\mathcal{L}$:

$$\mathcal{\hat{A}} = \mathcal{A} \cup \mathcal{L}$$

This results in an interleaved thought-action-observation execution pipeline:
```
[Context / State] ---> [LLM Policy] ---> [Thought (L)] ---> [Action (A)]
       ^                                                           |
       |                                                           v
  [New Context] <--- [Observation (O)] <--- [Environment Execution]
```

## Two-Way Cognitive Synergy

1.  **Reason to Act (Top-Down)**: The model uses language thoughts to perform high-level planning, decompose complex goals into subgoals, track execution progress, and dynamically adjust strategies or handle exceptions when actions fail.
2.  **Act to Reason (Bottom-Up)**: The model executes actions to interact with external environments (e.g. database APIs, search engines, physical environments) and retrieves observations. This external feedback grounds the model's reasoning, preventing fact hallucination and error propagation.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [reasoning-trace](reasoning-trace.md) | [action-generation](action-generation.md) | [chain-of-thought-prompting](chain-of-thought-prompting.md) | [inferential-reasoning](../philosophy-epistemology/inferential-reasoning.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [shunyu-yao](../../entities/people/shunyu-yao.md) | [karthik-narasimhan](../../entities/people/karthik-narasimhan.md) | [google](../../entities/projects/google.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [react-synergizing-reasoning-and-acting](../../summaries/behavioral-science/react-synergizing-reasoning-and-acting.md)