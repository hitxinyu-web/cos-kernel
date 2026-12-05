---
title: Concept Discovery
type: concept
tier: L1
tags:
- interpretability
- latent-space
- knowledge-extraction
origin: dream | 2026-05-18
---
# 🔍 Concept Discovery

## 📌 Definition
**Concept Discovery** is the process of identifying and isolating semantically meaningful "nodes" of knowledge from the high-dimensional latent representations of a neural network. Unlike linear probing (which verifies if a *known* concept exists), Discovery seeks to find *new* concepts that the agent has developed autonomously.

## 🚀 Key Frameworks
### 1. Convex Optimization (DeepMind Approach)
- **Problem**: Finding a vector $v$ in latent space that consistently separates "positive" examples (where a concept is active) from "negative" ones.
- **Advantage**: High sample efficiency (requires only 10-25 samples), allowing for rapid iteration over potential "unlabeled" features.

### 2. Concept Probing
- Mapping latent activations to human-understandable outputs to see which neurons or directions represent specific domain features.

## ⚖️ Validation Methods
A discovered "concept" is only valid if it passes:
- **Consistency**: Is it present across multiple similar scenarios?
- **Potency**: Does it have a measurable impact on the agent's decision-making?
- **[teachability-benchmark](../behavioral-science/teachability-benchmark.md)**: Can it be used to improve the performance of a student agent that previously lacked this specific knowledge?

## 🧬 Related Knowledge Artifacts

### 🟢 [!KNOWLEDGE] (Concepts)
- m-h-knowledge-gap : The source of new concepts.
- [dynamic-concepts](dynamic-concepts.md) : Concepts derived from search/time.

### 🔵 [!SUMMARY] (Summaries)
- alphazero-knowledge-gap : Practical implementation in Chess.