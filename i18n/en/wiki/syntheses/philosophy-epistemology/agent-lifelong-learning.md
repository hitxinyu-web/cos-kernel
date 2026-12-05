---
title: "Agent Lifelong Learning and Self-Evolution: LLM-Wiki as a Cognitive Scaffold"
date: 2026-04-07
type: synthesis
level: L3
tags:
- synthesis
- ai-agents
- lifelong-learning
- self-evolution
- llm-wiki
tier: L3
origin: "dream | 2026-05-18"
updated_at: "2026-12-05"
lang: "en"
source_sha256: "7a83de8bf565"
---
# 🤖 Agent Lifelong Learning and Self-Evolution: LLM-Wiki as a Cognitive Scaffold

> [!SUMMARY]
> This synthesis cross-pollinates the engineering practice of the **[LLM-Wiki Architecture](../../../../../wiki/summaries/philosophy-epistemology/llm-wiki.md)**, the **[4-W Theoretical Framework for Self-Evolving Agents](../../../../../wiki/summaries/behavioral-science/self-evolving-agents-survey.md)**, the **AlphaZero knowledge-gap and teachability criterion**, and the **[Weightless Inference Discipline](../../../../../wiki/summaries/noetic-science/llm-wiki-synthesis-session.md)**. We argue that LLM-Wiki operates as a non-parametric **[Cognitive Scaffold](../../../../../wiki/concepts/philosophy-epistemology/cognitive-scaffold.md)** enabling AI agents to achieve *Context Evolution* and *Governed Architectural Evolution*—compounding cross-session cognitive capability without incurring the catastrophic forgetting of weight fine-tuning.

## 🗺️ Structural Mapping of Evolutionary Mechanisms (Evolutionary Mapping)```mermaid
graph TD
    subgraph Self_Evolving_Theory ["Self-Evolution Theory: The 4-W Framework"]
        What["What: Evolution Loci<br/>Context / Tools / Architecture"]
        When["When: Evolution Timing<br/>Intra / Inter-test-time"]
        How["How: Evolution Methods<br/>Episodic Memory / Negative Feedback / Teachability Check"]
    end

    subgraph LLM_Wiki_Practice ["Cognitive OS v2.1 Engineering Practice"]
        Nodes["Nodes: L1 Concepts + L2 Atoms + L3"]
        Ops["Ops: Ingest / Query / Dream / Lint"]
        Gov["Governance: Locked GEMINI.md +<br/>Carbon Propose-Only Sign-off"]
    end

    What -. "Physical Substrate" .-> Nodes
    When -. "Trigger Timing" .-> Ops
    How -. "Negative Feedback & Anti-Drift" .-> Gov

    Ops_I["Ingest & Dream: Write / Consolidate"] -->|Inter-test| Nodes
    Ops_Q["Query & Socratic: Live Retrieval"] -->|Intra-test| Nodes
    Ops_L["Lint & Audit: Immune Pruning / Proposals"] -->|Carbon Approval| Gov
```

---

## 🪐 1. Physical Dimensionality Reduction of Evolution Loci (What to Evolve)

Under the 4-W framework of [self-evolving-agents-survey](../../../../../wiki/summaries/behavioral-science/self-evolving-agents-survey.md), agent self-evolution spans four loci: **Models, Context, Tools, and Architecture** ([self-evolution-loci](../../../../../wiki/concepts/philosophy-epistemology/self-evolution-loci.md)). LLM-Wiki reduces costly, high-risk weight updates into non-parametric context and white-box rule evolution:

- **Persistent Externalization of Memory**: Rather than relying on fine-tuning to memorize new facts, context is structured into `origin`-traced Markdown entities, concepts, and predictive atoms ([knowledge-persistence](../../../../../wiki/concepts/philosophy-epistemology/knowledge-persistence.md)), while [weightless inference and mandatory node traversal](../../../../../wiki/concepts/philosophy-epistemology/lineage-purity.md) suppress parametric hallucination ([llm-wiki-synthesis-session](../../../../../wiki/summaries/noetic-science/llm-wiki-synthesis-session.md)).
- **Tool and Skill Crystallization**: Analogous to [Voyager](../../../../../wiki/entities/ai-agents/voyager-agent.md) accumulating an executable skill library in the action domain, Cognitive OS crystallizes `.agents/skills/` workflows and deterministic verification scripts (`lint.py`, `fact_sweep.py`, `audit-engine.py`) in the knowledge domain.

## 🔄 2. Cross-Temporal Engineering Closed Loop (When & How to Evolve)

1. **Inter-test-time Evolution = `/wiki-ingest` + `/wiki-dream`**: After reading or task execution, `raw/` sources are compiled into L2 summaries carrying predictive atoms with ripple updates; offline cycles execute dual-engine replay (backward verification + forward emergence) to crystallize L3 syntheses.
2. **Intra-test-time Evolution = `Query` + `/wiki-socratic`**: When answering complex queries, the agent first reads injected hot memory and the top-level map in `wiki/index.md`, corrects reasoning paths on the fly along L3 syntheses (such as [llm-wiki-synthesis](../../../../../wiki/syntheses/philosophy-epistemology/llm-wiki-synthesis.md)), and files high-value derivations back as new L3 nodes.
3. **Reward-Based Negative Feedback = `/wiki-lint` 23-Check Immune Audit**: Periodic scans for broken links, orphan nodes, stale syntheses, compression distortion, and injection-budget overruns form a deterministic negative-feedback loop (corresponding to the compliance and safety guardrails of [self-evolving-agents-survey](../../../../../wiki/summaries/behavioral-science/self-evolving-agents-survey.md)).
4. **Active Knowledge Discovery = Bridging the $M \setminus H$ Gap & Teachability Filtering**: Under the AlphaZero knowledge-gap paradigm, machine representations contain regularities not yet conceptualized by humans (the $M \setminus H$ knowledge gap), which must be surfaced via [concept-discovery](../../../../../wiki/concepts/noetic-science/concept-discovery.md) and [dynamic-concepts](../../../../../wiki/concepts/noetic-science/dynamic-concepts.md) and screened by the **teachability criterion**—if a new L3 synthesis fails to improve downstream cross-session retrieval and reasoning efficiency, it is an invalid concept and should be pruned; meanwhile, [halting-policy](../../../../../wiki/concepts/philosophy-epistemology/halting-policy.md) ([fixed-point-consolidation](../../../../../wiki/concepts/philosophy-epistemology/fixed-point-consolidation.md)) prevents dream collisions from diverging indefinitely.

## ⚡ 3. Governance Correction for "Architectural Evolution": From Autonomous Rewriting to Carbon-Sovereign Asymmetric Rollback

Among the four pillars of [self-evolution-loci](../../../../../wiki/concepts/philosophy-epistemology/self-evolution-loci.md), **Architectural Evolution** is both the hardest and the most vulnerable to goal drift:

- **Boundary Correction from Early Exploration**: Early exploratory designs considered allowing the agent to directly edit `GEMINI.md` during `Lint` cycles for "architectural self-rewriting" (*was exploratory design until 2026-11-22*). Operational practice and security audits demonstrated that allowing an agent to mutate its own constitution during routine metabolic cycles invites prompt-injection contamination and objective drift.
- **Cognitive OS v2.1 Governance Law (as-of: 2026-12-05)**: The active constitution ([GEMINI](../../../../../GEMINI.md) §2.5 & §7) enforces SHA-256 `schema.lock` read-only protection over `GEMINI.md`—routine `ingest / dream / query` cycles must never modify the constitution. When `lint` or concept discovery exposes systemic friction, silicon agents operate in **propose-only** mode, submitting written proposals that can be applied and re-locked only after carbon approval in the Visual Ingest Auditor.
- **Asymmetric Rollback & Compounding Negative Knowledge**: Following [asymmetric-rollback-skill-evolution](../../../../../wiki/concepts/behavioral-science/asymmetric-rollback-skill-evolution.md), whenever a skill, script, or schema change is rolled back or rejected, the executable rule is reverted while the failed hypothesis and root cause are permanently logged in `wiki/maintenance/skill-impact.md` ([negative-knowledge-ledger](../../../../../wiki/concepts/behavioral-science/negative-knowledge-ledger.md)), ensuring lifelong learning compounds both positive insights and permanent negative lessons.

## 🧬 4. Ultimate Trajectory: A Governed External Neocortex

At the intersection of [llm-wiki](../../../../../wiki/summaries/philosophy-epistemology/llm-wiki.md), [self-evolving-agents-survey](../../../../../wiki/summaries/behavioral-science/self-evolving-agents-survey.md), and the carbon-silicon co-governance constitution, LLM-Wiki transcends "external storage" to become a **white-box, auditable, asymmetrically rollbackable lifelong-learning cognitive scaffold**—allowing agent capability to compound alongside external structured topology and a permanent negative-knowledge ledger rather than remaining trapped inside a static parametric window (see [compiled-wiki-tri-pole-architecture-synthesis](../../../../../wiki/syntheses/behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md) for the full tri-pole architectural synthesis).

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (Horizontal Synapses)
> - **Entities**: [andrej-karpathy](../../../../../wiki/entities/people/andrej-karpathy.md) | [voyager-agent](../../../../../wiki/entities/ai-agents/voyager-agent.md)
> - **Concepts**: [wiki-architecture](../../../../../wiki/concepts/philosophy-epistemology/wiki-architecture.md) | [operations-workflow](../../../../../wiki/concepts/philosophy-epistemology/operations-workflow.md) | [knowledge-persistence](../../../../../wiki/concepts/philosophy-epistemology/knowledge-persistence.md) | [self-evolution-loci](../../../../../wiki/concepts/philosophy-epistemology/self-evolution-loci.md) | [concept-discovery](../../../../../wiki/concepts/noetic-science/concept-discovery.md) | [dynamic-concepts](../../../../../wiki/concepts/noetic-science/dynamic-concepts.md) | [lineage-purity](../../../../../wiki/concepts/philosophy-epistemology/lineage-purity.md) | [cognitive-scaffold](../../../../../wiki/concepts/philosophy-epistemology/cognitive-scaffold.md) | [halting-policy](../../../../../wiki/concepts/philosophy-epistemology/halting-policy.md) | [fixed-point-consolidation](../../../../../wiki/concepts/philosophy-epistemology/fixed-point-consolidation.md) | [negative-knowledge-ledger](../../../../../wiki/concepts/behavioral-science/negative-knowledge-ledger.md) | [asymmetric-rollback-skill-evolution](../../../../../wiki/concepts/behavioral-science/asymmetric-rollback-skill-evolution.md)

> [!SUMMARY] 📈 Tiers (Vertical Navigation)
> - **L2 Summaries**: [llm-wiki](../../../../../wiki/summaries/philosophy-epistemology/llm-wiki.md) | [self-evolving-agents-survey](../../../../../wiki/summaries/behavioral-science/self-evolving-agents-survey.md) | [llm-wiki-synthesis-session](../../../../../wiki/summaries/noetic-science/llm-wiki-synthesis-session.md)
> - **L3 Syntheses**: [llm-wiki-synthesis](../../../../../wiki/syntheses/philosophy-epistemology/llm-wiki-synthesis.md) | [compiled-wiki-tri-pole-architecture-synthesis](../../../../../wiki/syntheses/behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)