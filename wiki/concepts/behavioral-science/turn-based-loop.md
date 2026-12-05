---
title: "Turn-based Loop"
type: "concept"
tier: "L1"
tags:
  - agentic-loops
  - prompting-techniques
  - behavioral-science
origin: "ingest | raw/articles/2026/06/30/loop-engineering-getting-started-with-loops.md"
---

# Turn-based Loop

> [!NOTE]
> A **Turn-based Loop** (sometimes called an **interactive agent loop**) is a manual, human-directed agent execution cycle. It is triggered by a real-time user prompt, and the agent iterates on context-gathering, action, and self-checks until it decides the task is done or needs additional human instruction.

## Behavioral Flow
```
[User Prompt] ──► [Context Gathering] ──► [Action Execution] ──► [Self-Evaluation]
      ▲                                                                 │
      │                                                                 ▼
[Next Prompt] ◄───────────────────────[Return Output]◄───────────[Exit Condition Met?]
```

1.  **Trigger**: The user writes a prompt (e.g., "Create a like button component").
2.  **Cycle**: The agent performs code edits, runs validation tests, checks workspace states, and repeats internal cycles.
3.  **Stop Condition**: The agent evaluates that the requirements are satisfied, or determines it lacks information, and returns control to the user.
4.  **Iteration**: The user inspects the output and sends the next prompt, initiating the next turn.

## Steering and Custom Verification Skills

Turn-based loops can suffer from model overconfidence or premature termination. To optimize correctness:
*   **Verification Anchors**: The user can supply a `SKILL.md` file (e.g., `verify-frontend-change`) outlining quantitative checks.
*   **Empirical Checks**: Skills should instruct the agent to run local dev servers, verify UI states in a headless browser, capture screenshots, and audit console error logs, rather than assuming success because a script compiled.
*   **Verification Loop**: If any check in the skill fails, the agent must recursively fix the issue and re-verify before ending the turn.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [loop-engineering](loop-engineering.md) | [goal-based-loop](goal-based-loop.md) | [time-based-loop](time-based-loop.md) | [proactive-loop](proactive-loop.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [delba-de-oliveira](../../entities/people/delba-de-oliveira.md) | [michael-segner](../../entities/people/michael-segner.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [loop-engineering-getting-started-with-loops](../../summaries/behavioral-science/loop-engineering-getting-started-with-loops.md)