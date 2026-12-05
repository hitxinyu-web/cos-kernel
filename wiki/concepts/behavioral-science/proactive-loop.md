---
title: "Proactive Loop"
type: "concept"
tier: "L1"
tags:
  - agentic-loops
  - multi-agent-systems
  - behavioral-science
origin: "ingest | raw/articles/2026/06/30/loop-engineering-getting-started-with-loops.md"
---

# Proactive Loop

> [!NOTE]
> A **Proactive Loop** is an advanced orchestration pattern that runs fully autonomous agent streams in the background. It combines schedulers, deterministic validation gates, custom skills, subagent workflows, and permission bypasses to ingest, execute, and verify recurring tasks without real-time human intervention.

## Architectural Composition

A proactive loop is engineered by composing several distinct agentic primitives:
```
                  [Event / Cron Schedule]
                             │
                             ▼
  ┌─────────────────────────────────────────────────────┐
  │  1. ROUTINE CONTROLLER                              │
  │     - Spawns process via cloud scheduler (/schedule)│
  └──────────────────────────┬──────────────────────────┘
                             │
                             ▼
  ┌─────────────────────────────────────────────────────┐
  │  2. AUTO MODE EXECUTION                             │
  │     - Bypasses terminal sandboxing permission gate  │
  └──────────────────────────┬──────────────────────────┘
                             │
                             ▼
  ┌─────────────────────────────────────────────────────┐
  │  3. DYNAMIC WORKFLOWS                               │
  │     - Orchestrates parallel task subagents          │
  │     - Adversarial reviewer subagents (/code-review) │
  └──────────────────────────┬──────────────────────────┘
                             │
                             ▼
  ┌─────────────────────────────────────────────────────┐
  │  4. VERIFICATION GATES                              │
  │     - Custom domain checks (SKILL.md)               │
  │     - Deterministic evaluator exit (/goal)          │
  └──────────────────────────┬──────────────────────────┘
                             │
                             ▼
                          [Exit]
```

1.  **Cloud Scheduling (`/schedule`)**: Dictates when the routine initiates (e.g., "check project feedback for bug reports every hour").
2.  **Auto Mode**: Permits the agent to execute shell commands and modify code without stopping to prompt the user for permission at each turn.
3.  **Dynamic Workflows**: Orchestrates multiple subagents to solve subtasks in parallel (e.g., exploring three distinct bug fixes in separate Git worktrees and using a "judge" model to adversarially review them).
4.  **Verification Skills & Exit Criteria (`/goal` + `SKILL.md`)**: Enforces a strict stop condition so the routine shuts down cleanly once all tasks are completed or turn caps are hit.

## Application Scenarios

Proactive loops are suited for well-defined, stream-oriented engineering pipelines:
*   **Continuous Bug Patching**: Triaging feedback, creating minimal repro test cases, implementing fixes, and submitting PRs.
*   **Dependency Migration**: Tracking package security updates, executing automated refactoring scripts, running tests, and updating lockfiles.
*   **Workspace Linting & Self-Healing**: Periodically auditing the codebase or wiki for broken links, schema mutations, or formatting discrepancies.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [loop-engineering](loop-engineering.md) | [turn-based-loop](turn-based-loop.md) | [goal-based-loop](goal-based-loop.md) | [time-based-loop](time-based-loop.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [delba-de-oliveira](../../entities/people/delba-de-oliveira.md) | [michael-segner](../../entities/people/michael-segner.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [loop-engineering-getting-started-with-loops](../../summaries/behavioral-science/loop-engineering-getting-started-with-loops.md)