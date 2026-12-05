---
title: "Extended Thinking"
type: "concept"
tier: "L1"
tags:
  - reasoning-tokens
  - thinking-budget
  - behavioral-science
origin: "ingest | raw/clippings/2026/07/18/context-windows.md"
---

# Extended Thinking

> [!NOTE]
> **Extended Thinking** (also referred to as **Reasoning Tokens**) is an LLM execution mechanism where the model generates a hidden or structured reasoning trace before outputting its final response. This allows the model to plan, verify logic, and recover from errors during complex reasoning steps.

## ⚙️ Token Dynamics & Budgets

Extended thinking tokens count toward context constraints with specific API behaviors:
*   **Max Token Budget**: The user allocates a thinking budget as a subset of the `max_tokens` parameter.
*   **Billing Classification**: Thinking tokens are billed as **output tokens** when first generated. If preserved in subsequent turns, they are billed as **input tokens**.
*   **History Preservation Styles**:
    *   *Preservation Models* (e.g., Claude Opus 4.5+, Claude Sonnet 4.6+): Retain previous thinking traces in the input context of subsequent turns.
    *   *Stripping Models*: Automatically strip prior thinking blocks from message history when passed back to conserve the context window ceiling.

## 🤝 Synergy with Tool Use

Integrating extended thinking with tool use introduces strict API contracts:
```
Input Turn (User Msg + Tools Configuration)
      ↓
Output Turn (Thinking block + Tool call parameters)
      ↓
Tool Result Turn (MUST return raw unmodified Thinking block + Tool results)
      ↓
Final Turn (Claude reads results and generates answer or next action)
```

1.  **Cryptographic Signatures**: The API signs thinking blocks cryptographically to verify authenticity. When passing a `tool_result` block, the client **must** pass the exact, unmodified thinking block that preceded the tool call. Modifying any characters in the thinking block triggers a signature validation error.
2.  **Interleaved Thinking**: Smarter models support thinking between tool executions, allowing them to review a tool's output and re-allocate reasoning tokens before issuing the next tool call.


---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [context-engineering](context-engineering.md) | [attention-budget](attention-budget.md) | [context-awareness](context-awareness.md) | [tokens](tokens.md) | [react-agent-architecture](react-agent-architecture.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [context-windows](../../summaries/behavioral-science/context-windows.md) | [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md)