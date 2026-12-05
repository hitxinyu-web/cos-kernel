---
title: Adaptive Heuristic Critic (AHC)
type: concept
tier: L1
origin: dream | 2026-05-18
---
# Adaptive Heuristic Critic (AHC)

**Adaptive Heuristic Critic (AHC)** is an early reinforcement learning architecture, a precursor to modern **Actor-Critic** methods.

## Architecture
It consists of two main components:
1. **Evaluation Network (Critic)**: Learns to predict the discounted cumulative reinforcement (utility) of states using TD methods.
2. **Policy Network (Actor)**: Learns to select actions. It is adjusted based on the "TD Error" from the critic—if an action leads to a better state than expected, its merit is increased.

## Comparison with Q-Learning
While q-learning combines evaluation and policy into a single Q-function, AHC separates them. Long-Ji Lin (1992) noted that AHC is often more sensitive to replaying "non-policy actions" during [experience-replay](experience-replay.md) compared to Q-learning.

---
### 🧬 Related Knowledge Artifacts
> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [experience-replay](experience-replay.md)

> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [self-improving-reactive-agents](../../summaries/behavioral-science/self-improving-reactive-agents.md)