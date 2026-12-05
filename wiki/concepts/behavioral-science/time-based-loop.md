---
title: "Time-based Loop"
type: "concept"
tier: "L1"
tags:
  - agentic-loops
  - cron-scheduling
  - behavioral-science
origin: "ingest | raw/articles/2026/06/30/loop-engineering-getting-started-with-loops.md"
---

# Time-based Loop

> [!NOTE]
> A **Time-based Loop** (also known as a **scheduled agent loop**) is a recurring agent cycle triggered automatically at set time intervals. It is primarily used to poll external systems, monitor ongoing environment changes, or execute routine maintenance tasks.

## Behavioral Flow
```
[Interval Timer Fires] ──► [Poll External System] ──► [Execute Work Action]
            ▲                                                 │
            │                                                 ▼
[Wait for Next Interval] ◄────[Otherwise]◄────[Exit Condition Met? (e.g. PR Merged)]
                                                     │
                                                     ▼
                                                   [Exit]
```

1.  **Trigger**: Triggered periodically by a scheduler (e.g., "every 5 minutes" or "every morning").
2.  **Cycle**: The agent boots up, gathers context from the target external system (e.g., Slack, GitHub, database logs), executes any necessary edits or responses, and shuts down.
3.  **Stop Condition**: The loop runs indefinitely until manually canceled by the user, or until a target event terminates the process (e.g., the PR CI passes and the PR is merged).

## Primitives in Claude Code

*   **Local Polling (`/loop`)**: Runs a prompt recursively on a local interval directly on the host machine (e.g., `/loop 5m check my PR, address review comments, and fix failing CI`). If the host computer is shut down, the loop terminates.
*   **Cloud Scheduling (`/schedule`)**: Deploys the loop prompt to a cloud scheduler routine. This allows the routine to execute independently of the user's local terminal state.

## Optimization Strategies

Because time-based loops run repeatedly, they can waste resources if misconfigured:
*   **Interval Matching**: Set the polling frequency to match the natural update rate of the external source. (e.g., polling a PR every 10 minutes is appropriate; polling it every 10 seconds causes excessive token waste).
*   **Event-Driven Alternatives**: Where possible, transition time-based loops to event-driven triggers (webhooks) so the agent only executes when an actual change occurs.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [loop-engineering](loop-engineering.md) | [turn-based-loop](turn-based-loop.md) | [goal-based-loop](goal-based-loop.md) | [proactive-loop](proactive-loop.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [delba-de-oliveira](../../entities/people/delba-de-oliveira.md) | [michael-segner](../../entities/people/michael-segner.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [loop-engineering-getting-started-with-loops](../../summaries/behavioral-science/loop-engineering-getting-started-with-loops.md)