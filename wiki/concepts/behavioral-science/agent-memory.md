---
title: "Agent Memory"
type: "concept"
tier: "L1"
origin: "ingest | raw/articles/2026/11/06/components-of-agent-memory.md"
tags:
  - "agent-memory"
  - "context-engineering"
  - "memory-hierarchy"
  - "behavioral-science"
---

# Agent Memory

> [!NOTE]
> **Agent Memory** is experiential knowledge that an AI agent acquires through user interactions and task execution and retains **across sessions** as external context it can read later. It is distinct from parametric weight updates, single-session in-context learning, and within-session **[compaction](compaction.md)**.

---

## 🏗️ The Four-Layer Memory Hierarchy

Anthropic's empirical framework structures agent memory into four tiers ordered by abstraction level and loading cost:

1.  **Transcripts (Ground Truth Layer)**: Searchable raw event logs of sessions (messages, tool calls, tool results). High fidelity, high volume; serves as the ultimate ground truth for verifying upper layers.
2.  **Memory Notes (Episodic Capture Layer)**: Salient observations, verified rules, and traps written by the agent during a session to a persistent store (e.g., Markdown files). Immediately available to subsequent sessions, but vulnerable to initial misjudgment and environmental drift.
3.  **Memory Representations (Compiled Semantic Layer)**: Structured, interlinked artifacts such as **[wikis](../philosophy-epistemology/wiki-architecture.md)** compiled offline via **[agent-dreaming](agent-dreaming.md)**. Act as navigational maps that synthesize facts across documents and sessions.
4.  **Injected Context (Always-On Working Layer)**: A small, curated index preemptively loaded at the start of every session (e.g., Claude Code's `MEMORY.md`, capped at 200 lines / 25 KB) so the agent knows what it knows without having to search first.

---

## 🎯 Core Properties & Design Trade-offs

*   **Memory as Prediction**: Writing a rule or verified fact to memory is a prediction that a future session will need that pattern without re-deriving it. Frontier models (e.g., Opus 5 / 5.5) can close the learning loop autonomously—recording not just rules, but *how* they were verified and known failure traps.
*   **Salience Judgment vs. Indiscriminate Archiving**: Effective memory stores *derived, non-obvious knowledge* (strategies, plans, tested heuristics) rather than ephemeral state readable from the environment. Archiving everything leads to staleness and maintenance overhead (e.g., Sonnet 3.7 writing 413 files / 978 KB in *Pokémon Red* vs. Fable 5's 10 files / 43 KB).
*   **The Steering Paradox**: Explicit memory instructions help weaker models significantly (nearly doubling Sonnet 4.6's CL-Bench score), whereas rigid constraints like "record only failures" actively hurt frontier models (Opus 5 −0.234) by overriding their superior salience judgment.
*   **Hybrid Retrieval Synergy**: Compiled memory representations (wikis) perform best when paired with raw search tools—improving accuracy on multi-document synthesis while cutting per-query token consumption.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-dreaming](agent-dreaming.md) | [dynamic-workflow-wiki-compilation](dynamic-workflow-wiki-compilation.md) | [context-engineering](context-engineering.md) | [compaction](compaction.md) | [structured-note-taking](structured-note-taking.md) | [wiki-architecture](../philosophy-epistemology/wiki-architecture.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [lance-martin](../../entities/people/lance-martin.md) | [claude-managed-agents](../../entities/projects/claude-managed-agents.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md) | [claude-knowledge-wiki-quickstart](../../summaries/behavioral-science/claude-knowledge-wiki-quickstart.md)