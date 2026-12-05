---
title: Teachability Benchmark
type: concept
tier: L1
tags:
- validation
- pedagogy
- agents
origin: dream | 2026-05-18
---
# 🎓 Teachability Benchmark

## 📌 Definition
The **Teachability Benchmark** is a validation framework used to determine if an extracted "unlabeled" concept is semantically meaningful. It posits that a true concept must be "teachable"—i.e., it can be used to improve the performance of a student agent through a targeted curriculum.

## 🧪 Process
1. **Extraction**: Identify a potential concept vector in a teacher network.
2. **Curriculum Design**: Select training data (prototypes) where the concept is highly active.
3. **Training**: Train a student network (which previously lacked this knowledge) on this specific curriculum.
4. **Verification**: Measure the student's performance gain. If the gain is significant, the concept is validated as **Semantically Potent**.

## 🗝️ Significance for LLM-Wiki
This benchmark moves interpretability from "passive observation" to "active verification." It ensures that the concepts we store in the Wiki are functional and can be "taught" back to the agent in future contexts to improve performance.

## 🧬 Related Knowledge Artifacts

### 🟢 [!KNOWLEDGE] (Concepts)
- [concept-discovery](../noetic-science/concept-discovery.md) : The preceding step.
- m-h-knowledge-gap : What is being taught.

### 🔵 [!SUMMARY] (Summaries)
- alphazero-knowledge-gap : Implementation in AlphaZero.