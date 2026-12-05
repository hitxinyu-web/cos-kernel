---
title: "The Evolution of CLS First Principles (1995-2016)"
type: "synthesis"
tier: "L3"
origin: "dream | 2026-05-15"
updated_at: "2026-12-05"
tags:
  - "neuroscience"
  - "cls-theory"
  - "epistemology"
---

# The Evolution of CLS First Principles (1995–2016)

> [!INSIGHT]
> The shift from CLS 1.0 (1995) to CLS 2.0 (2016) marks a transition from **Defensive Isolation** (preventing [catastrophic-interference](../../concepts/philosophy-epistemology/catastrophic-interference.md) via slow interleaved transfer) to **Adaptive Synergy** (using schemas, priority-weighted replay, and big-loop recurrence to accelerate integration and cross-episode inference).

## 1. CLS 1.0 (1995): The "Interleaved Firewall" Era
- **Primary Source**: *Why There Are Complementary Learning Systems in the Hippocampus and Neocortex: Insights From the Successes and Failures of Connectionist Models of Learning and Memory* ([why-there-are-complementary-learning-systems-in-the-hippocampus-and-neocortex](../../summaries/philosophy-epistemology/why-there-are-complementary-learning-systems-in-the-hippocampus-and-neocortex.md)).
- **Authors**: [james-l-mcclelland](../../entities/people/james-l-mcclelland.md), [bruce-l-mcnaughton](../../entities/people/bruce-l-mcnaughton.md), and [randall-c-oreilly](../../entities/people/randall-c-oreilly.md).
- **Core Computational Discovery**: In overlapping distributed networks, discovering shared domain structure (e.g., Rumelhart's semantic hierarchy) **requires** small-step interleaved learning; focused or large-step updates trigger [catastrophic-interference](../../concepts/philosophy-epistemology/catastrophic-interference.md) (e.g., McCloskey & Cohen's 1989 AB–AC collapse to 0% vs. human >50% retention, or focused `penguin` training corrupting all animal/plant `can` properties). Conversely, reducing overlap suppresses interference but kills generalization (French, 1991).
- **Mechanistic Architecture**:
  - **Hippocampus**: Sparse, conjunctive [pattern-separation](../../concepts/philosophy-epistemology/pattern-separation.md) (CA3 attractors) enables one-shot episodic binding without self-interference, then acts as an offline interleaved teacher via ~100 ms sharp-wave [hippocampal-replay](../../concepts/philosophy-epistemology/hippocampal-replay.md) during quiet rest and slow-wave sleep (Wilson & McNaughton, 1994).
  - **Neocortex**: Gradual statistical integrator modeled by $\Delta S_c(t) = C \cdot S_h(t)(1 - S_c(t)) - D_c S_c(t)$, matching multi-species retrograde amnesia gradients from ~5 days (rat food preference) and 28 days (rat contextual fear) to ~10 weeks (monkeys) and years (humans).
- **Axiom & Boundary**: *To learn fast without destroying shared structure, learn separately and consolidate slowly* — though the 1995 paper already noted an open schema-congruence caveat (Bartlett, 1932) if cortico-hippocampal compression pathways rely on slow weights.

## 2. CLS 2.0 (2016): The "Schema & Big-Loop" Era
- **Primary Source**: *What Learning Systems Do Intelligent Agents Need? Complementary Learning Systems Theory Updated* ([cls-theory-updated](../../summaries/philosophy-epistemology/cls-theory-updated.md)).
- **Authors**: [dharshan-kumaran](../../entities/people/dharshan-kumaran.md), [demis-hassabis](../../entities/people/demis-hassabis.md), and [james-l-mcclelland](../../entities/people/james-l-mcclelland.md).
- **Three Architectural Breakthroughs**:
  1. **[schema-dependent-consolidation](../../concepts/philosophy-epistemology/schema-dependent-consolidation.md)**: When new evidence aligns with an existing neocortical schema, the neocortex can bypass prolonged slow interleaving and integrate rapidly without catastrophic collapse (resolving CLS 1.0's strict slow-only dichotomy).
  2. **Priority-Weighted [hippocampal-replay](../../concepts/philosophy-epistemology/hippocampal-replay.md)**: Replay is not uniform; episodes are prioritized by salience (reward prediction error or novelty), biasing long-term statistical consolidation toward high-leverage experience.
  3. **Big-Loop Recurrence (`[[remerge-model]]`)**: Episodic traces do not merely replay passively into cortex; cyclic hippocampus–neocortex recirculation supports zero-shot cross-episode generalization and multi-hop relational inference.
- **Axiom**: *Knowledge integration speed is governed by the structural fit between the incoming signal and existing schemas, amplified by prioritized replay.*

## 🤖 Connection to Modern AI & Heart Universe Cognitive OS

| Dimension | CLS 1.0 (1995) | CLS 2.0 (2016) | Cognitive OS v2.1 Mapping |
| :--- | :--- | :--- | :--- |
| **Fast Memory** | Sparse CA3/CA1 attractor traces ([pattern-separation](../../concepts/philosophy-epistemology/pattern-separation.md)) | Salience-prioritized episodic store | `wiki/hippocampus-buffer.md` & L2 Summaries (`wiki/summaries/`) |
| **Consolidation** | Slow interleaved sharp-wave replay ($\Delta S_c = C S_h(1-S_c) - D_c S_c$) | Schema-accelerated merge + priority replay | `/wiki-dream` offline replay & `/wiki-ingest` schema-guided writing |
| **Inference** | Direct recall or gradual cortical extraction | Big-Loop Recurrence ([remerge-model](../../concepts/philosophy-epistemology/remerge-model.md)) | Multi-hop L3 synthesis with adaptive [halting-policy](../../concepts/philosophy-epistemology/halting-policy.md) |
| **LLM Parallel** | Full fine-tuning (slow, high interference risk) | LoRA / In-Context Learning / External Compiled Wiki | Weightless external memory (`wiki/`) governed by locked [GEMINI](../../../GEMINI.md) schema |

> [!IMPORTANT]
> In Heart Universe Cognitive OS v2.1, `wiki/` operationalizes CLS 2.0: [GEMINI](../../../GEMINI.md) + `wiki/index.md` act as the top-down Schema guiding fast, schema-congruent ingestion, while `/wiki-dream` implements prioritized Big-Loop replay across L2 Predictive Atoms to forge L3 syntheses without mutating parametric weights (see [cls-wiki-architecture-mapping](cls-wiki-architecture-mapping.md)).

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [james-l-mcclelland](../../entities/people/james-l-mcclelland.md) | [bruce-l-mcnaughton](../../entities/people/bruce-l-mcnaughton.md) | [randall-c-oreilly](../../entities/people/randall-c-oreilly.md) | [dharshan-kumaran](../../entities/people/dharshan-kumaran.md) | [demis-hassabis](../../entities/people/demis-hassabis.md)
> - **Concepts**: [complementary-learning-systems](../../concepts/philosophy-epistemology/complementary-learning-systems.md) | [catastrophic-interference](../../concepts/philosophy-epistemology/catastrophic-interference.md) | [pattern-separation](../../concepts/philosophy-epistemology/pattern-separation.md) | [hippocampal-replay](../../concepts/philosophy-epistemology/hippocampal-replay.md) | [schema-dependent-consolidation](../../concepts/philosophy-epistemology/schema-dependent-consolidation.md) | [remerge-model](../../concepts/philosophy-epistemology/remerge-model.md) | [halting-policy](../../concepts/philosophy-epistemology/halting-policy.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [why-there-are-complementary-learning-systems-in-the-hippocampus-and-neocortex](../../summaries/philosophy-epistemology/why-there-are-complementary-learning-systems-in-the-hippocampus-and-neocortex.md) | [cls-theory-updated](../../summaries/philosophy-epistemology/cls-theory-updated.md)
> - **L3 Syntheses**: [cls-wiki-architecture-mapping](cls-wiki-architecture-mapping.md) | [predictive-episodic-architecture](../noetic-science/predictive-episodic-architecture.md)