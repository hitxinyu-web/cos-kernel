---
title: 'The Compounding Intellect: LLM-Wiki Evolution'
date: 2026-04-06
type: synthesis
tags:
- synthesis
- knowledge-management
- theory
- meta-work
tier: L3
origin: "dream | 2026-05-18"
updated_at: "2026-12-05"
---
# 🧩 The Compounding Intellect: LLM-Wiki Evolution

> [!SUMMARY]
> This synthesis integrates [vannevar-bush](../../entities/people/vannevar-bush.md)'s Memex (1945), [Voyager](../../entities/ai-agents/voyager-agent.md)'s persistent skill library (2023), and [andrej-karpathy](../../entities/people/andrej-karpathy.md)'s LLM-Wiki pattern ([llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md)) with empirical lessons from [llm-wiki-synthesis-session](../../summaries/noetic-science/llm-wiki-synthesis-session.md) and [self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md). It traces how a stateless RAG loop evolves into a persistent, governed, compounding Cognitive OS.

## 🗺️ Knowledge Atlas & Metabolic Evolution
```mermaid
graph TD
    subgraph Tiers [纵轴: 认知梯度]
        L0["L0: Raw Sources<br/>(Immutable Truth)"]
        L1["L1: Locked Schema<br/>(GEMINI.md + schema.lock)"]
        L2["L2: Summaries & Atoms<br/>(Predictive Atoms + Buffer)"]
        L3["L3: Syntheses<br/>(Integrated Narratives)"]
    end

    subgraph Nodes [横轴: 知识节点]
        Ent["Entities<br/>(Carbon / Silicon / Projects)"]
        Con["Concepts<br/>(5 Scientific Departments)"]
    end

    subgraph Ops [代谢引擎: v1 四柱 → v2.1 七技]
        P["Pre-Ingest & Ingest"]
        Q["Query & Socratic"]
        D["Dream (Offline Replay)"]
        A["Audit (Carbon Sign-off)"]
        L["Lint (23-Check Immune Audit)"]
    end

    L0 --> P
    P --> L2
    L2 --> D
    D --> L3
    L2 -- Extracts --> Ent
    L2 -- Extracts --> Con
    L1 -- Governs --> Ops
    Ops -- Verified by --> A
    L -- Protects --> Tiers
    L -- Protects --> Nodes
```

---

## 🏛️ Part 1: Historical Lineage — From Memex to Compiled Wiki
The history of cognitive tooling is the history of **externalizing associative memory**:
- **[vannevar-bush](../../entities/people/vannevar-bush.md) (1945)**: Proposed the **Memex** to overcome rigid hierarchical indexing via *Associative Trails*, but lacked an automated maintainer to prevent link rot and bookkeeping fatigue ([llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md)).
- **[Voyager](../../entities/ai-agents/voyager-agent.md) (2023)**: Proved in the action domain that an LLM can accumulate a persistent, executable **Skill Library** across episodes instead of re-deriving solutions from scratch ([self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md)).
- **[andrej-karpathy](../../entities/people/andrej-karpathy.md) (2024/2026)**: Bridged the automation deficit in the knowledge domain by positioning the LLM as an incremental **wiki compiler and bookkeeper** operating across three physical layers: immutable `raw/`, LLM-maintained `wiki/`, and governing `Schema` (`GEMINI.md`) ([llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md)).

## 🏗️ Part 2: The Logic of Persistence & Weightless Discipline
- **Breaking RAG Statelessness**: Standard RAG treats retrieval as read-once discovery, forcing redundant multi-document reasoning on every prompt with zero intellectual compounding ([llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md)). Persistent [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) amortizes compilation cost across repeated queries—while respecting the boundary identified in [borges-map-trap](../../concepts/behavioral-science/borges-map-trap.md) (compile wikis for multi-document synthesis and recurring queries, not one-off lookups).
- **[lineage-purity](../../concepts/philosophy-epistemology/lineage-purity.md) as Anti-Drift Guardrail**: Early synthesis testing ([llm-wiki-synthesis-session](../../summaries/noetic-science/llm-wiki-synthesis-session.md)) exposed an immediate failure mode—LLMs instinctively skip reading atomic notes and backfill from parametric weights. To turn a wiki into a trustworthy [cognitive-scaffold](../../concepts/philosophy-epistemology/cognitive-scaffold.md), Heart Universe enforces **Mandatory Node Traversal** (physically read underlying L2s/concepts before L3 synthesis) and **Weightless Inference** (treat the LLM as a reasoning CPU over physical files, never an oracle).

## 🔄 Part 3: From Four Metabolic Pillars to Cognitive OS v2.1
- **Original Four Pillars** (*was baseline workflow until 2026-05-18*, per [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md) & [operations-workflow](../../concepts/philosophy-epistemology/operations-workflow.md)): `Pre-Ingest` (file placement/digitization), `Ingest` (L2 extraction + ripple updates), `Query` (multi-page retrieval & query persistence), and `Lint` (health checks for contradictions and orphans).
- **Cognitive OS v2.1 Expansion** (*as-of: 2026-12-05*, see [compiled-wiki-tri-pole-architecture-synthesis](../behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)): To close the gap between passive filing and active consolidation, the engine added:
  1. **Offline Dual-Engine Replay (`/wiki-dream`)**: Backward verification + forward emergence across Predictive Atoms.
  2. **Online Socratic Replay (`/wiki-socratic`)**: Pedagogical interrogation to weld carbon-silicon understanding.
  3. **Carbon Sovereignty Audit (`/wiki-audit`)**: Visual Ingest Auditor v4.0 separating silicon proposal from carbon git-commit sign-off.
  4. **23-Check Immune Audit (`/wiki-lint` + `fact_sweep.py`)**: Deterministic protection against broken links, stale L3 syntheses, budget overflow, and unauthorized `GEMINI.md` schema drift.

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [andrej-karpathy](../../entities/people/andrej-karpathy.md) | [vannevar-bush](../../entities/people/vannevar-bush.md) | [voyager-agent](../../entities/ai-agents/voyager-agent.md)
> - **Concepts**: [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) | [operations-workflow](../../concepts/philosophy-epistemology/operations-workflow.md) | [knowledge-persistence](../../concepts/philosophy-epistemology/knowledge-persistence.md) | [self-evolution-loci](../../concepts/philosophy-epistemology/self-evolution-loci.md) | [lineage-purity](../../concepts/philosophy-epistemology/lineage-purity.md) | [cognitive-scaffold](../../concepts/philosophy-epistemology/cognitive-scaffold.md) | [borges-map-trap](../../concepts/behavioral-science/borges-map-trap.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md) | [self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md) | [llm-wiki-synthesis-session](../../summaries/noetic-science/llm-wiki-synthesis-session.md)
> - **L3 Syntheses**: [agent-lifelong-learning](agent-lifelong-learning.md) | [compiled-wiki-tri-pole-architecture-synthesis](../behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)