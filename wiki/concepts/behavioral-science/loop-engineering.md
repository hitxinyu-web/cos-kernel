---
title: "Loop Engineering"
type: "concept"
tier: "L1"
tags:
  - agentic-systems
  - systems-engineering
  - behavioral-science
origin: "ingest | raw/articles/2026/06/30/loop-engineering-getting-started-with-loops.md"
---

# Loop Engineering

> [!VISUAL] 🌐 [Agent Fundamentals Training · Loop Types](../../../visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html)

> [!NOTE]
> **Loop Engineering** (also known as **agentic loop design**) is a software engineering methodology that focuses on structuring autonomous AI agent behaviors as repeating, self-correcting cycles of work bounded by strict execution gates and stop conditions. It transitions the paradigm of AI interaction from static, single-turn prompting to dynamic, closed-loop state machines.

## Loop Engineering vs. Prompt Engineering

| Dimension | Prompt Engineering | Loop Engineering |
| --- | --- | --- |
| **Cognitive Horizon** | Single-turn execution (one input, one output) | Multi-turn execution (iterative cycles) |
| **State Management** | Static (model generates response based on initial prompt) | Dynamic (model reads feedback, evaluates, and alters actions) |
| **Correctness Gate** | Human-in-the-loop checking after output | Autonomous self-verification against criteria |
| **Resource Profile** | Constant, predictable token usage | Variable, dependent on exit convergence |

## Core Anatomy of an Agent Loop

A complete agent loop consists of four primary components:
```
    [Trigger Event]
          │
          ▼
   ┌──────────────┐
   │  1. Context  │◄───────────────────────────┐
   │  Gathering   │                            │
   └──────┬───────┘                            │
          │                                    │
          ▼                                    │
   ┌──────────────┐                            │
   │  2. Action   │                            │
   │  Execution   │                            │
   └──────┬───────┘                     (Loop Iteration)
          │                                    │
          ▼                                    │
   ┌──────────────┐                            │
   │ 3. Cognitive │                            │
   │  Evaluation  │                            │
   └──────┬───────┘                            │
          │                                    │
          ▼                                    │
   ┌──────────────┐                            │
   │ 4. Stop Gate ├─[Stop Condition Met]─► [Exit]
   │  Condition   ├─[Otherwise]────────────────┘
   └──────────────┘
```

1.  **Trigger**: The mechanism that initiates the loop (e.g., user input, time-based scheduler, or external webhooks/events).
2.  **Action Execution**: The primitives or tools used by the agent to modify its workspace (e.g., executing terminal commands, editing files, or calling APIs).
3.  **Cognitive Evaluation**: The feedback mechanisms that assess the current state (e.g., unit test suites, browser console auditors, or compiler reports).
4.  **Stop Gate / Exit Criteria**: The hard stop condition that prevents infinite looping, usually verifying deterministic parameters (e.g. Lighthouse score $\ge 90$) or hitting a turn limit (e.g. max 5 tries).

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [turn-based-loop](turn-based-loop.md) | [goal-based-loop](goal-based-loop.md) | [time-based-loop](time-based-loop.md) | [proactive-loop](proactive-loop.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [delba-de-oliveira](../../entities/people/delba-de-oliveira.md) | [michael-segner](../../entities/people/michael-segner.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [loop-engineering-getting-started-with-loops](../../summaries/behavioral-science/loop-engineering-getting-started-with-loops.md)