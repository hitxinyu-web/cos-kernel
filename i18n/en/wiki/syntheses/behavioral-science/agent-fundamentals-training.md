---
title: "Agent Fundamentals Training (60–90 min)"
type: "synthesis"
tier: "L3"
origin: "dream | wiki-visual | 2026-07-19"
updated_at: "2026-12-05"
lang: "en"
source_sha256: "f734c97cd1f5"
tags:
  - agentic-systems
  - training
  - neural-artifacts
  - behavioral-science
---

# Agent Fundamentals Training · Invariant Principles (60–90 min)

> [!VISUAL] 🌐 [Interactive Deck: Agent Fundamentals Training](../../../../../visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html)

> [!ABSTRACT]
> A **principles-layer** training syllabus distilled from 8 Phase 2-calibrated foundational AI Agent L2 pillars: Token & Transformer Attention Budgets → Context Rot & Lost-in-the-Middle → Context Engineering → ReAct & Loop Engineering → Agent Harness → Statistical Hallucination Theorems & Verification Gates. Vendor-specific model parameters and reverse-engineered thresholds are relegated to case-study footnotes rather than the core curriculum.

## 🎯 Learning Outcomes

By the end of the session, participants should be able to:

1. Explain token flow across a single agent turn and the core Transformer complexity trade-off ($O(n^2 d)$ sequence attention budget vs. constant $O(1)$ path length, [attention-is-all-you-need](../../../../../wiki/summaries/behavioral-science/attention-is-all-you-need.md)).
2. Explain why "fitting in context" does not equal "using context well" ([attention-budget](../../../../../wiki/concepts/behavioral-science/attention-budget.md), [context-rot](../../../../../wiki/concepts/behavioral-science/context-rot.md), and the [lost-in-the-middle-effect](../../../../../wiki/concepts/behavioral-science/lost-in-the-middle-effect.md) where mid-context retrieval on 300 KV pairs plunges to 45.6%, [lost-in-the-middle-how-language-models-use-long-contexts](../../../../../wiki/summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)).
3. Sketch the ReAct `Thought → Action → Observation` closed loop (contrasting 56% hallucination under pure CoT vs. 0% under ReAct, [react-synergizing-reasoning-and-acting](../../../../../wiki/summaries/behavioral-science/react-synergizing-reasoning-and-acting.md)), and choose an appropriate loop topology and halting condition for a given task ([loop-engineering-getting-started-with-loops](../../../../../wiki/summaries/behavioral-science/loop-engineering-getting-started-with-loops.md)).
4. Specify at least two [context-engineering](../../../../../wiki/concepts/behavioral-science/context-engineering.md) moves (high-altitude prompting, hybrid progressive disclosure, compaction, and structured note-taking, [effective-context-engineering-for-ai-agents](../../../../../wiki/summaries/behavioral-science/effective-context-engineering-for-ai-agents.md)) and one [agent-harness](../../../../../wiki/concepts/behavioral-science/agent-harness.md) division-of-labor pattern (generator–evaluator decoupling + the Scaffolding Scarcity subtraction principle, [harness-design-long-running-apps](../../../../../wiki/summaries/behavioral-science/harness-design-long-running-apps.md)).
5. Understand the statistical roots of hallucination (the Good-Turing singleton-rate lower bound + binary grading across 9/10 mainstream benchmarks that penalizes abstention, [why-language-models-hallucinate](../../../../../wiki/summaries/behavioral-science/why-language-models-hallucinate.md); three hallucination families and four lifecycle causes, [sirens-song-llm-hallucination-survey](../../../../../wiki/summaries/behavioral-science/sirens-song-llm-hallucination-survey.md)), and treat tests, citations, and explicit confidence-gated abstention as endogenous loop components.

## 🗺️ Deck Map & Chapters (12 slides)

| # | Slide | Chapter / Theme | Primary nodes |
|---|---|---|---|
| 00 | Cover | — | — |
| 01 | Roadmap / Course Map | — | This page |
| 02 | Tokens | **Ch1: Tokens & Attention Computation** | [tokens](../../../../../wiki/concepts/behavioral-science/tokens.md) · [tokenization](../../../../../wiki/concepts/behavioral-science/tokenization.md) · [tiktoken](../../../../../wiki/concepts/behavioral-science/tiktoken.md) |
| 03 | Attention budget | **Ch1: Tokens & Attention Computation** | [attention-budget](../../../../../wiki/concepts/behavioral-science/attention-budget.md) · [context-rot](../../../../../wiki/concepts/behavioral-science/context-rot.md) · [kv-cache](../../../../../wiki/concepts/behavioral-science/kv-cache.md) |
| 04 | Lost-in-the-middle | **Ch2: Long Context & Retrieval Performance** | [lost-in-the-middle-effect](../../../../../wiki/concepts/behavioral-science/lost-in-the-middle-effect.md) · [u-shaped-performance-curve](../../../../../wiki/concepts/behavioral-science/u-shaped-performance-curve.md) |
| 05 | Context engineering | **Ch2: Long Context & Retrieval Performance** | [context-engineering](../../../../../wiki/concepts/behavioral-science/context-engineering.md) · [compaction](../../../../../wiki/concepts/behavioral-science/compaction.md) · [structured-note-taking](../../../../../wiki/concepts/behavioral-science/structured-note-taking.md) |
| 06 | Chapter 3 Overview | **Ch3: Loop Engineering & Harness Architecture** | [loop-engineering](../../../../../wiki/concepts/behavioral-science/loop-engineering.md) |
| 07 | ReAct | **Ch3: Loop Engineering & Harness Architecture** | [react-agent-architecture](../../../../../wiki/concepts/behavioral-science/react-agent-architecture.md) · [reasoning-trace](../../../../../wiki/concepts/behavioral-science/reasoning-trace.md) · [action-generation](../../../../../wiki/concepts/behavioral-science/action-generation.md) |
| 08 | Loop engineering | **Ch3: Loop Engineering & Harness Architecture** | [loop-engineering](../../../../../wiki/concepts/behavioral-science/loop-engineering.md) · [goal-based-loop](../../../../../wiki/concepts/behavioral-science/goal-based-loop.md) |
| 09 | Harness | **Ch3: Loop Engineering & Harness Architecture** | [agent-harness](../../../../../wiki/concepts/behavioral-science/agent-harness.md) · [self-evaluation](../../../../../wiki/concepts/behavioral-science/self-evaluation.md) |
| 10 | Hallucination | **Ch4: Hallucination Theorems & Uncertainty Calibration** | [llm-hallucination](../../../../../wiki/concepts/behavioral-science/llm-hallucination.md) · [is-it-valid](../../../../../wiki/concepts/behavioral-science/is-it-valid.md) |
| 11 | Invariant checklist & References | **End: Capstone Checklist & Provenance** | This page |

## ⏱️ Timing & Pedagogical Design

| Mode | Duration | Cuts |
|---|---|---|
| Compact | ~60 min | Shorten slides 04 / 08 sandboxes; run checklist verbally |
| Standard | ~75–90 min | Full deck + two interactive rounds (Token / U-curve or ReAct / Quiz) |

- **Principles Layer (Required)**: Mechanisms, failure modes, and transferable engineering moves.
- **Case Layer (Footnotes)**: Specific context window sizes, 33K compaction trigger thresholds and 9-section compression templates, plus cost breakdowns for RetroForge (`$9` vs. `$200`) and the Opus 4.6 DAW build (`$124.70`).
- **Deliberate Gaps (Next Module)**: Formalized tool/function-calling · Memory tiering · Permissions / HITL / sandboxing · Agent evaluation · End-to-end RAG pipelines.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (Horizontal Synapses)
> - **Concepts**: [tokens](../../../../../wiki/concepts/behavioral-science/tokens.md) | [attention-budget](../../../../../wiki/concepts/behavioral-science/attention-budget.md) | [context-rot](../../../../../wiki/concepts/behavioral-science/context-rot.md) | [lost-in-the-middle-effect](../../../../../wiki/concepts/behavioral-science/lost-in-the-middle-effect.md) | [react-agent-architecture](../../../../../wiki/concepts/behavioral-science/react-agent-architecture.md) | [loop-engineering](../../../../../wiki/concepts/behavioral-science/loop-engineering.md) | [context-engineering](../../../../../wiki/concepts/behavioral-science/context-engineering.md) | [agent-harness](../../../../../wiki/concepts/behavioral-science/agent-harness.md) | [llm-hallucination](../../../../../wiki/concepts/behavioral-science/llm-hallucination.md) | [neural-artifacts](../../../../../wiki/concepts/noetic-science/neural-artifacts.md) | [vision-superhighway](../../../../../wiki/concepts/noetic-science/vision-superhighway.md)

> [!SUMMARY] 📈 Tiers (Vertical Navigation)
> - **L2 Summaries**: [attention-is-all-you-need](../../../../../wiki/summaries/behavioral-science/attention-is-all-you-need.md) | [react-synergizing-reasoning-and-acting](../../../../../wiki/summaries/behavioral-science/react-synergizing-reasoning-and-acting.md) | [loop-engineering-getting-started-with-loops](../../../../../wiki/summaries/behavioral-science/loop-engineering-getting-started-with-loops.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../../../../wiki/summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md) | [effective-context-engineering-for-ai-agents](../../../../../wiki/summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [harness-design-long-running-apps](../../../../../wiki/summaries/behavioral-science/harness-design-long-running-apps.md) | [sirens-song-llm-hallucination-survey](../../../../../wiki/summaries/behavioral-science/sirens-song-llm-hallucination-survey.md) | [why-language-models-hallucinate](../../../../../wiki/summaries/behavioral-science/why-language-models-hallucinate.md)