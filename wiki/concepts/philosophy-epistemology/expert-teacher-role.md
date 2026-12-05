---
title: 'Expert Teacher Role: Human-in-the-Loop Validation'
type: concept
tier: L1
tags:
- teaching
- reinforcement-learning
- human-ai
origin: dream | 2026-05-18
---
# 🎓 Expert Teacher Role

## 📌 Definition
The **Expert Teacher Role** is a specialized interaction pattern where a human (or a more advanced agent) provides high-quality guidance and validation to a learning agent, significantly accelerating its policy optimization.

## 🗝️ Core Functions
1. **Curated Experience**: The teacher selects "textbook" scenarios for the agent to learn from, avoiding the high cost of random exploration.
2. **Signal Filtering**: The teacher identifies which discovered concepts (M-H Gap) are functionally useful and which are hallucinations or noise.
3. **Teachability Verification**: The teacher measures learning progress by testing if the agent can successfully pass on knowledge to a simpler "student" model.

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [teachability-benchmark](../behavioral-science/teachability-benchmark.md) | [self-improving-reactive-agents](../../summaries/behavioral-science/self-improving-reactive-agents.md)

> [!SUMMARY] 📈 Tiers