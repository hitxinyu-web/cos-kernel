---
title: "REMERGE Model"
type: "concept"
tier: "L1"
origin: ingest | research/cls-theory-updated
---

# REMERGE Model

The **REMERGE** model (Recurrent Episodic Memory and Retrieval with Generalization) is a computational model that explains how the hippocampal system can support rapid inference and generalization, even while using sparse, pattern-separated codes for individual memories.

## Mechanism: Big-Loop Recurrence
Unlike traditional exemplar models which only perform a single pass of similarity computation based on external inputs, REMERGE implements a "big-loop" recurrence between the hippocampus (conjunctive layer) and neocortical regions like the Entorhinal Cortex (feature layer). 

When a cue is presented:
1. It activates related episodic traces in the hippocampus.
2. These traces project back to the feature layer, recreating the features of those memories.
3. The newly activated features act as a combined, self-generated cue that recirculates back into the hippocampus, activating further related memories.

## Facilitating Inference
This recurrent similarity computation allows the network to discover higher-order relationships. For example, in a paired associative inference task, presenting item A might activate the `AB` memory trace. The retrieved `B` feature then recirculates to activate the `BC` memory trace, ultimately allowing the system to infer the `A-C` relationship without the two items ever having been experienced together.

This demonstrates that the [complementary-learning-systems](complementary-learning-systems.md) architecture does not restrict the hippocampus to rigid, isolated item-memory; instead, the dynamic interaction of distinct traces can synthesize novel insights.

---
### 🧬 Related Knowledge Artifacts
> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [complementary-learning-systems](complementary-learning-systems.md)

> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [cls-theory-updated](../../summaries/philosophy-epistemology/cls-theory-updated.md)