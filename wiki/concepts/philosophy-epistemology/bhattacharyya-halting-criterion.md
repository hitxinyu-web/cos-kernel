---
title: "Bhattacharyya Halting Criterion"
type: "concept"
tier: "L1"
origin: "ingest | [[memo-episodic-memory]]"
tags:
  - "dream-cycle"
  - "information-theory"
  - "consolidation"
---

# Bhattacharyya Halting Criterion

The **Bhattacharyya Halting Criterion** is a mathematical threshold used to determine the termination of iterative cognitive processes, specifically the **[Dream Cycle](dream-cycle-logic.md)**. It measures the "Semantic Delta" (change in meaning) between consecutive hops of a memory consolidation cycle.

## 1. Mathematical Foundation
Based on the Bhattacharyya distance between probability distributions of search results:
$$D_B(P, Q) = -\ln(BC(P, Q))$$
Where $BC$ is the Bhattacharyya coefficient. In the context of the [heart-universe-wiki](../../entities/projects/heart-universe-wiki.md), it is simplified to the overlap and shift in the set of retrieved nodes between **Hop $n$** and **Hop $n+1$**.

## 2. Application in Dream Cycle
The criterion prevents computational redundancy (over-thinking) by stopping the **[Cross-Domain Collision](dream-cycle-logic.md)** phase when the retrieval landscape stabilizes.

- **Halting Threshold**: If $D_B < \epsilon$ (where $\epsilon$ is typically 10% new nodes), the system assumes it has reached a **Fixed Point**.
- **Significance**: It ensures that the [Offline Replay](hippocampal-replay.md) remains efficient and avoids "hallucinating" connections where none exist.

## 3. Cognitive Analogy
This mirrors the **[epistemic-homeostasis](epistemic-homeostasis.md)** mechanism in biological brains, where the consolidation process stops once the "Surprise" (prediction error) of the new association is minimized.

### 🧬 Related Knowledge Artifacts
> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [dream-cycle-logic](dream-cycle-logic.md) | [epistemic-homeostasis](epistemic-homeostasis.md) | [systematic-consolidation](systematic-consolidation.md)
> - **Syntheses**: [hippocampal-replay](hippocampal-replay.md)