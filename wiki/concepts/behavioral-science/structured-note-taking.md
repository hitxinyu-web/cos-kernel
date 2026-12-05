---
title: "Structured Note-Taking"
type: "concept"
tier: "L1"
tags:
  - agentic-memory
  - state-persistence
  - behavioral-science
origin: "ingest | raw/clippings/2026/07/18/effective-context-engineering-for-ai-agents.md"
---

# Structured Note-Taking

> [!NOTE]
> **Structured Note-Taking** (or **Agentic Memory**) is a context engineering pattern where an agent programmatically records, updates, and structures task goals, environmental maps, and operational metrics in an external file (e.g., `NOTES.md` or a database) outside its active context window, reading it back dynamically to maintain coherence across session resets.

## ⚙️ Mechanics of Agentic Memory

Unlike parametric weights or standard database storage, structured note-taking is actively managed by the model itself:
1.  **Write/Edit Action**: The agent uses file-writing or key-value memory tools to log milestones, checklist items, and discovered rules during its execution loop.
2.  **State Persistence**: The notes file is kept outside the chat message history, preventing it from being cleared during conversational **[compaction](compaction.md)** or window resets.
3.  **Read Action**: At the beginning of a fresh context window or during decision-making turns, the agent reads the notes file to instantly re-establish its situational awareness and objective alignment.

## 🎯 Case Studies & Benchmarks

*   **Claude Plays Pokémon (2025/2026)**: Anthropic's agent maintained a structured log of its Pokémon levels, exploration maps of game routes, and combat strategies across thousands of continuous gameplay frames. This external note-taking enabled complex, multi-hour progression loops that are impossible under standard single-context limits.
*   **Claude Code**: Utilizes a dynamic checklist framework (e.g. `task.md` or design logs) to track subtasks during large refactoring runs.
*   **Anthropic Memory API**: An official Beta tool that provides a file-based storage layer for agents to read and write key project states across chat sessions.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [context-engineering](context-engineering.md) | [compaction](compaction.md) | [attention-budget](attention-budget.md) | [context-rot](context-rot.md) | [react-agent-architecture](react-agent-architecture.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)