---
title: "Agent Dreaming (Sleep-Time Compute)"
type: "concept"
tier: "L1"
origin: "ingest | raw/articles/2026/11/06/components-of-agent-memory.md"
tags:
  - "agent-dreaming"
  - "sleep-time-compute"
  - "agent-memory"
  - "memory-consolidation"
  - "behavioral-science"
---

# Agent Dreaming (Sleep-Time Compute)

> [!NOTE]
> **Agent Dreaming** (also termed **Sleep-Time Compute**) is the offline use of idle compute between agent sessions to replay session transcripts, audit and repair existing memory notes, compile cross-session representations (such as wikis), and curate the injected context loaded into future sessions.

---

## 🧠 Neuroscientific Grounding

Inspired by Complementary Learning Systems (CLS) and biological sleep replay (**[experience-replay](experience-replay.md)**, **[systematic-consolidation](../philosophy-epistemology/systematic-consolidation.md)**):
*   During active sessions ("waking"), an agent focuses on task execution and captures fast, potentially noisy episodic traces (transcripts and in-session notes).
*   During offline periods ("dreaming"), the agent looks *backward* across transcripts with full hindsight—distilling verified knowledge and reorganizing long-term memory without stealing attention from live tasks.

---

## 🌙 Five Operational Capabilities

1.  **Error Correction via Transcript Grounding**: Compares stored memory notes against raw session transcripts to catch and rewrite false assumptions or drifted facts (e.g., fixing the misrecorded PokéCenter location in *Pokémon Red* to escape an infinite ledge-drop loop).
2.  **Representation Compilation**: Incrementally builds, merges, and prunes linked **[wikis](../philosophy-epistemology/wiki-architecture.md)** over large corpora or multi-session histories (scaling dreaming from 2 to 128 sessions on a 420M-token corpus lifted wiki-only QA from 13% to 48%).
3.  **Hierarchical Promotion & Demotion**: Floats high-leverage pointers into the top **Injected Context** layer while pushing granular details down into linked pages, keeping always-on context compact to preserve instruction adherence.
4.  **Goal-Directed Restructuring**: Iteratively reflects on downstream evaluation failures to rewrite memory-building instructions (e.g., shifting from shared summary tables to one-agent-per-contract verbatim pages raised LAB fact recall from 72% to 100%).
5.  **Graph Self-Healing**: Scans across sessions to detect broken links, repoint dangling references to canonical pages, and synthesize missing structural pages (such as indexes or escalation logs).

---

## ⚠️ Failure Modes & Open Constraints

*   **Compute & Cadence Cost**: Re-auditing all memories continuously is prohibitive; dreaming cadence must prioritize volatile or high-access memories.
*   **Borges Map Trap**: Without abstraction discipline, dreaming can produce representations larger than the raw source corpus (e.g., `1.77×` expansion) that add maintenance cost without compression value.
*   **Availability Latency**: Background consolidation avoids distracting live turns, but newly consolidated insights are unavailable until the dreaming pass completes.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-memory](agent-memory.md) | [dynamic-workflow-wiki-compilation](dynamic-workflow-wiki-compilation.md) | [experience-replay](experience-replay.md) | [systematic-consolidation](../philosophy-epistemology/systematic-consolidation.md) | [wiki-architecture](../philosophy-epistemology/wiki-architecture.md) | [agent-harness](agent-harness.md)
> - **Entities**: [anthropic](../../entities/projects/anthropic.md) | [lance-martin](../../entities/people/lance-martin.md) | [claude-managed-agents](../../entities/projects/claude-managed-agents.md)
>
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md) | [claude-knowledge-wiki-quickstart](../../summaries/behavioral-science/claude-knowledge-wiki-quickstart.md)