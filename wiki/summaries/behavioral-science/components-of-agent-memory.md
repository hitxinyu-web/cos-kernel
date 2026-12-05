---
title: "The components of agent memory"
type: "summary"
tier: "L2"
origin: "ingest | raw/articles/2026/11/06/components-of-agent-memory.md"
author: "[[lance-martin]]"
published: 2026-11-06
tags:
  - "agent-memory"
  - "agent-dreaming"
  - "sleep-time-compute"
  - "context-engineering"
  - "memory-hierarchy"
  - "wiki-architecture"
---

# The components of agent memory

> [!NOTE]
> This L2 summary distills Anthropic Engineering's research post on **[agent-memory](../../concepts/behavioral-science/agent-memory.md)** and **[agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md)** (offline consolidation / sleep-time compute). Drawing an explicit parallel to human hippocampal-neocortical consolidation, it introduces a four-layer memory hierarchy and evaluates how memory notes, salience judgment, steering, and dreaming perform across CL-Bench 1.0, *Pokémon Red*, Stainless (350K internal files / ~420M tokens), and Harvey LAB legal benchmarks.

---

## 🧠 Biological Analogy & The 4-Layer Memory Hierarchy

Anthropic defines **[agent-memory](../../concepts/behavioral-science/agent-memory.md)** as knowledge an agent gains from experience across sessions and retains as readable context—explicitly distinct from weight updates, in-context learning, and **[compaction](../../concepts/behavioral-science/compaction.md)**.

Mirroring human hippocampal encoding and offline sleep replay, the architecture divides memory into four hierarchical layers orchestrated by **[agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md)**:
```
┌──────────────────────────────────────────────────────────┐
│  4. Injected Context (Preemptively loaded every session) │ ◄── Kept small (e.g., MEMORY.md ≤200 lines / 25 KB)
├──────────────────────────────────────────────────────────┤
│  3. Memory Representations (e.g., Linked Wikis)          │ ◄── Navigable maps across sessions/corpora
├──────────────────────────────────────────────────────────┤
│  2. Memory Notes (Salient observations written in-turn)  │ ◄── Fast capture; prone to error or drift
├──────────────────────────────────────────────────────────┤
│  1. Transcripts (Searchable raw event log)               │ ◄── Ground truth for offline verification
└──────────────────────────────────────────────────────────┘
         ▲  Dreaming runs offline from Transcripts upward & bidirectionally across layers
```

---

## 📊 Key Empirical Findings

### 1. Memory as Prediction & Closing the Learning Loop (CL-Bench 1.0)
On a database QA benchmark using **[claude-managed-agents](../../entities/projects/claude-managed-agents.md)** with a persistent memory directory:
*   **Stateless vs. Memory**: Frontier models gained substantially from cross-session memory (Opus 5.5: `0.655 → 0.838`; Sonnet 5.5: `0.644 → 0.833`; Opus 5: `0.564 → 0.828`; Opus 4.7: `0.383 → 0.700`; Sonnet 5: `0.306 → 0.610`).
*   **Evolution of Loop Closure**:
    *   *Sonnet 4.6* (`0.330 → 0.364`) scattered untested guesses across files.
    *   *Opus 4.7* consolidated into a single reference doc and marked confirmed vs. unconfirmed facts.
    *   *Opus 5 / 5.5 & Sonnet 5.5* closed the loop—recording validated rules, provenance of verification, and warnings about traps.

### 2. Salience Judgment (*Pokémon Red*, ~10,000 steps)
*   **Indiscriminate Archiving (Sonnet 3.7)**: Wrote **413 files** across 225 folders (**977,930 chars**), logging ephemeral screen state (money, map coordinates) that rapidly went stale. Spent 17 consecutive steps reorganizing "master" folders without taking a single game action. Earned **1 badge**.
*   **Selective Abstraction (Fable 5)**: Wrote **10 files** across 2 folders plus a `global.md` dashboard (**43,406 chars**), storing only non-obvious derived strategies, plans, and tested rules (e.g., varying Poké Ball timing after 3+ consecutive misses). Earned **4 badges** (and Opus 5.5 beat the game using the same compact approach).

### 3. Steering Paradox (Freedom vs. Fixed Rules)
*   **Weaker/Older Models Benefit from Explicit Steering**: Prompting Sonnet 4.6 to read memory before answering and explicitly test hypotheses nearly doubled its CL-Bench score (`0.364 → 0.641`). Sonnet 5 naturally read memory 9/10 times without prompting (vs. <50% for Sonnet 4.6).
*   **Frontier Models Hurt by Rigid Rules**: Imposing a fixed rule ("record only failures") degraded memory gains across models—especially frontier ones (Opus 5: **−0.234**; Opus 4.7: **−0.150**; Sonnet 4.6: −0.020). Best practice for frontier models: explain *what* memory is for, not *how* to use it.

---

## 🌙 Five Functions of Agent Dreaming

1.  **Correcting Memory Against Ground-Truth Transcripts**:
    *   In *Pokémon Red* (Mt. Moon), Claude miswrote that the PokéCenter was on the east side, declared "Mt Moon DONE," and repeatedly fell off a one-way ledge, backtracking all the way to Pewter City and never reaching Cerulean City.
    *   An offline dreaming pass verified the note against the raw session transcript, caught and fixed the error, allowing Claude to re-enter the cave and reach Cerulean City at action 1,935.
2.  **Building Navigable Memory Representations (Wikis)**:
    *   On Stainless's internal corpus (~350,000 files, ~420M tokens), scaling Opus 5 dreaming from 2 to 128 sessions grew wiki-only QA accuracy from **13% → 48%** (expanding from 103 pages / 766 links to 222 pages / 12,893 links).
    *   **Wiki + Search Synergy**: Combining the wiki with a search tool boosted accuracy from **54% → 61%** (vs. flat **53%** for search alone) while saving **~20,000 tokens per question**.
    *   **When Wikis Help vs. Hurt**: On a 24-question M&A benchmark requiring cross-document synthesis and arithmetic, wiki outperformed search alone (**87% vs. 73%**). On single-document lookup tasks (Harvey LAB), wikis showed no clear gain—and on one task suffered the *Borges Map Trap* (expanding 115 KB across 10 docs into 203 KB across 68 pages, `1.77×` the corpus, abstracting nothing).
3.  **Promoting Notes to Injected Context**:
    *   Dreaming floats high-value pointers into the top layer loaded at every session start (like Claude Code's `MEMORY.md`, capped at the first 200 lines or 25 KB as an index), while demoting details down the hierarchy with links so long instruction files don't degrade adherence.
4.  **Focusing Memory on Specific Goals (Iterative Instruction Refinement)**:
    *   On a LAB acquisition task, four concurrent agents overwriting a shared `provisions.md` table preserved only **41/57 (72%)** of graded contract facts.
    *   Running a failure-reflection loop rewrote the wiki-building instructions to assign **one agent per contract** quoting terms verbatim on dedicated pages, raising accuracy to **57/57 (100%)**.
5.  **Filling Cross-Session Gaps & Repairing Links**:
    *   A second dreaming pass on a LAB wiki (38 entries, 225 links) found 9 broken links pointing to a nonexistent `escrow-agreement` page, repointed them to `buyer-form-escrow-agreement`, and added 3 missing pages (index, instructions email, escalations), growing the graph to 41 entries / 278 links.

---

## ⚖️ Open Design Tensions

*   **In-Session vs. Offline Creation**: Writing notes in-turn captures immediate salience but distracts from the primary task; dreaming offloads compute to the background but delays availability.
*   **Freshness vs. Compute Cost**: Continuously auditing all memories is impractical; dreaming cadence should target volatile or frequently accessed memories.
*   **Representation Maintenance**: Combining transcript search with compiled representations (wikis) is powerful, but requires ongoing compute to prevent error/hallucination accumulation.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [agent-memory](../../concepts/behavioral-science/agent-memory.md) | [agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md) | [context-engineering](../../concepts/behavioral-science/context-engineering.md) | [compaction](../../concepts/behavioral-science/compaction.md) | [structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md) | [agent-harness](../../concepts/behavioral-science/agent-harness.md) | [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) | [experience-replay](../../concepts/behavioral-science/experience-replay.md)
> - **Entities**: [lance-martin](../../entities/people/lance-martin.md) | [anthropic](../../entities/projects/anthropic.md) | [claude-managed-agents](../../entities/projects/claude-managed-agents.md)
>
> [!SUMMARY] 📈 Tiers
> - **L3 Syntheses**: [anthropic-vs-heart-universe-wiki-synthesis](../../syntheses/behavioral-science/anthropic-vs-heart-universe-wiki-synthesis.md) | [compiled-wiki-tri-pole-architecture-synthesis](../../syntheses/behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)