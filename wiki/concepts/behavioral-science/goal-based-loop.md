---
title: "Goal-based Loop"
type: "concept"
tier: "L1"
tags:
  - agentic-loops
  - verification-engineering
  - behavioral-science
origin: "ingest | raw/articles/2026/06/30/loop-engineering-getting-started-with-loops.md"
---

# Goal-based Loop

> [!NOTE]
> A **Goal-based Loop** is an agent execution cycle designed to achieve a specific, verifiable outcome. It continues running recursively until the objective is accomplished or a maximum turn cap is reached. Rather than letting the primary agent judge its own completion, an external evaluator (such as a second LLM or a test suite) validates the exit criteria.

## Behavioral Architecture
```
[User Goal Input]
        │
        ▼
 ┌──────────────┐
 │ Agent Work   │◄─────────────────────────┐
 │ Cycle        │                          │
 └──────┬───────┘                          │
        │                                  │
        ▼                                  │
 ┌──────────────┐                          │
 │  Evaluator   ├─[Goal Not Met]──► [Retry / Fix Code]
 │  Stop Gate   ├─[Goal Met OR Max Turns]─┐
 └──────────────┘                         │
                                          ▼
                                       [Exit]
```

1.  **Trigger**: Spawned in real-time by a prompt declaring a success target (e.g., using the `/goal` command).
2.  **Validator Model / Script**: When the agent attempts to stop, the system invokes an evaluator model (or runs a script) to verify if the goal's exit criteria are satisfied. If not, the evaluator outputs the discrepancy and sends the agent back to work.
3.  **Exit Conditions**:
    *   *Success*: The evaluator confirms the target is achieved.
    *   *Boundary*: The predefined loop turn cap (iteration limit) is reached.

## Best Practices for Goal Formulation

To prevent infinite loops and ensure high success rates, goals must be structured around:
*   **Deterministic Metrics**: Rely on quantitative, machine-verifiable exit gates (e.g. "get the homepage Lighthouse score to 90 or above", "make 100% of unit tests pass").
*   **Explicit Turn Caps**: Protect token budgets by declaring a hard cap on iterations (e.g., "...stop after 5 tries").
*   **Detailed Failure Logs**: Feed the exact console outputs or error diffs back into the loop context so the agent can perform root-cause analysis and correct its code.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [loop-engineering](loop-engineering.md) | [turn-based-loop](turn-based-loop.md) | [time-based-loop](time-based-loop.md) | [proactive-loop](proactive-loop.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [delba-de-oliveira](../../entities/people/delba-de-oliveira.md) | [michael-segner](../../entities/people/michael-segner.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [loop-engineering-getting-started-with-loops](../../summaries/behavioral-science/loop-engineering-getting-started-with-loops.md)