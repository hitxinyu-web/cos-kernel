---
title: "MERLIN Architecture"
type: "concept"
tier: "L1"
origin: ingest | raw/papers/2018/03/22/unsupervised-predictive-memory-in-a-goal-directed-agent.md
---

# 🏗️ MERLIN Architecture

**Memory, Reinforcement Learning, and Inference Network** (MERLIN).

## Core Components
1. **MBP (Memory-Based Predictor)**: Acts as a "World Model".
2. **External Memory**: A matrix that stores the history of state variables.
3. **Policy**: Learns to act based on the content of the memory.

## Why it matters
It solves tasks with long delays and high **[partial-observability](partial-observability.md)** by ensuring memory formation is not limited by the reward signal or the backpropagation window.