---
title: "Compaction"
type: "concept"
tier: "L1"
tags:
  - context-management
  - summaries
  - behavioral-science
origin: "ingest | raw/clippings/2026/07/18/effective-context-engineering-for-ai-agents.md | raw/clippings/2026/04/01/david-wong-claude-code-compaction-reverse-engineered.md"
---

# Compaction

> [!NOTE]
> **Compaction** is a context engineering pattern where an agent's active message history is summarized, compressed, and re-initialized in a fresh context window once the token count approaches model or efficiency limits.

## ⚙️ Mechanics of Compaction

When the active token usage reaches a high-threshold:
1.  **Trigger Ceiling**: Auto-fires when conversation length reaches $\approx \text{Context Window} - 33,000$ tokens (e.g., at $\approx 167,000$ tokens for 200k window models) or manually via the `/compact` command.
2.  **Semantic Distillation (Forked Path)**: The history trace is sent in a separate parallel API call. To maximize output quality, the prompt requests a reasoning `<analysis>` scratchpad first, followed by a structured 9-section `<summary>`:
    *   *User intent*, *technical concepts*, *files touched*, *errors hit*, *user messages*, *pending tasks*, *current work*, and *next steps*.
    *   The reasoning scratchpad is discarded post-generation; the output summary can reach up to 17,000 tokens.
3.  **Destructive History Reset**: The existing chat logs are cleared and replaced with:
    *   A `* compacted` marker turn.
    *   The generated summary injected as a **User** turn (e.g. *"This session is being continued from a previous conversation..."*) representing context fed *to* the model.
    *   Up to 5 recently accessed files re-read from disk.
    *   Re-injected config states (e.g., `CLAUDE.md`, plan files, skill specifications).
```mermaid
sequenceDiagram
    participant Agent as Agent Execution Loop
    participant Context as Active Context Window
    participant Compactor as Compactor Model
    
    Agent->>Context: Generate tool outputs and turns (Tokens grow)
    Note over Context: Trigger: Context Window - 33K tokens reached
    Agent->>Compactor: Fork parallel call (shares prefix cache)
    Compactor->>Compactor: Write <analysis> reasoning & <summary>
    Compactor->>Agent: Return structured summary (max 17K tokens)
    Agent->>Context: Clear history and load [Marker + Summary as User turn + disk files + CLAUDE.md]
    Note over Context: Context window refreshed (Attention Budget restored)
```

## 💻 Industry Implementations (Claude Code)

*   **Forked Agent Caching**: The separate summary request matches the system prompt, tools, and message prefix of the main thread to ensure **prompt caching** hits. To avoid altering the cache key, the API call omits `max_tokens` (output limit) limits, letting it defaults to the model's max output.
*   **Session Memory**: A hybrid approach where old messages are compressed, but the most recent few turns are carried forward verbatim to preserve boundary context.
*   **Microcompaction**: Silently pruning old tool results or clearing tool contents when the session is idle for $>60$ minutes.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [context-engineering](context-engineering.md) | [attention-budget](attention-budget.md) | [context-rot](context-rot.md) | [structured-note-taking](structured-note-taking.md) | [react-agent-architecture](react-agent-architecture.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [david-wong](../../entities/people/david-wong.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [david-wong-claude-code-compaction-reverse-engineered](../../summaries/behavioral-science/david-wong-claude-code-compaction-reverse-engineered.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)
