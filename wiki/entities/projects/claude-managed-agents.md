---
title: "Claude Managed Agents"
type: "product"
tier: "L1"
category: "projects"
origin: "ingest | raw/projects/claude-knowledge-wiki/2026/11/22/README.md"
---

# Claude Managed Agents

> [!NOTE]
> **Claude Managed Agents** (Beta) is **[anthropic](anthropic.md)**'s hosted agent orchestration platform providing versioned **memory stores**, multi-agent **sessions**, **dynamic workflows**, and native **[agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md)** capabilities via the Anthropic SDK (`anthropic>=2.0.0`).

---

## ⚙️ Core Platform Primitives

*   **Versioned Memory Stores**: Persistent Markdown directories (mounted read-write during compilation/dreaming or read-only during querying, capped at 100 KB per file) that carry **[agent-memory](../../concepts/behavioral-science/agent-memory.md)** across sessions.
*   **Dynamic Workflows**: Single-session multi-agent execution graphs generated and coordinated by a Lead Agent (e.g., Extractors → Resolver → Analyzers → Organizer in **[dynamic-workflow-wiki-compilation](../../concepts/behavioral-science/dynamic-workflow-wiki-compilation.md)**), complete with budget caps and platform-level execution records.
*   **Dreaming (Offline Consolidation)**: Background workflows that read exported session transcripts (JSON event logs of `user.message`, `agent.message`, `agent.tool_use`, `agent.tool_result`) to verify, enrich, repair, and organize memory stores.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-memory](../../concepts/behavioral-science/agent-memory.md) | [agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md) | [dynamic-workflow-wiki-compilation](../../concepts/behavioral-science/dynamic-workflow-wiki-compilation.md) | [agent-harness](../../concepts/behavioral-science/agent-harness.md) | [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md)
> - **Entities**: [anthropic](anthropic.md) | [lance-martin](../people/lance-martin.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md) | [claude-knowledge-wiki-quickstart](../../summaries/behavioral-science/claude-knowledge-wiki-quickstart.md)