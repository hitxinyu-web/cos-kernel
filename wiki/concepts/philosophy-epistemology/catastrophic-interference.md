---
title: Catastrophic Interference
type: concept
tier: L1
origin: dream | 2026-05-18
---
# Catastrophic Interference

**Catastrophic Interference** (also known as Catastrophic Forgetting) is a phenomenon in neural networks where learning new information causes the abrupt and total loss of previously learned information.

## Mechanistic Cause
In a distributed representation (like a typical neural network), knowledge is stored in the overlap of weights. When a network is forced to adapt its weights rapidly to accommodate a new, distinct pattern, it destroys the precise configuration required to reconstruct old patterns.

## Theoretical Importance
This concept is the primary "forcing function" that necessitates **[complementary-learning-systems](complementary-learning-systems.md)**. Without a way to buffer new information (the Hippocampus) and slowly interleave it into long-term storage (the Neocortex), an intelligent agent would be unable to accumulate knowledge over time.

## Solutions in AI
- **Replay Buffers**: Storing and re-training on old data (common in Reinforcement Learning).
- **Elastic Weight Consolidation (EWC)**: Penalizing changes to weights that are important for old tasks.
- **LoRA/Adapters**: Freezing the main weights and learning only in a low-rank subspace.