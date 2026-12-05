---
title: Dynamic Concepts
type: concept
tier: L1
tags:
- reinforcement-learning
- search
- alphazero
origin: dream | 2026-05-18
---
# 🌀 Dynamic Concepts

## 📌 Definition
**Dynamic Concepts** are knowledge nodes derived from the temporal or search-based aspects of an agent's reasoning process, rather than static state snapshots. In the context of AlphaZero, these are extracted from **MCTS (Monte Carlo Tree Search)** statistics.

## ⚔️ vs. Static Concepts
| Feature | Static Concepts | Dynamic Concepts |
| :--- | :--- | :--- |
| **Source** | Board state (Piece positions) | Search tree (Visit counts, Value deltas) |
| **Nature** | Positional / Observational | Strategic / Procedural |
| **Example** | "Isolated Pawn", "Bishop Pair" | "Complex exchanges", "Long-term initiative" |

## 🧪 Extraction from Search
Dynamic concepts are identified by looking at the **MCTS Visit Counts** across different layers of the search tree. 
- If AlphaZero consistently prefers a specific "line" or trajectory that cannot be explained by static piece counts, it suggests a dynamic strategic concept is at play.
- The **Convex Optimization** framework is then applied to these search-based features to find a corresponding "dynamic vector" in the agent's policy/value heads.

## 🧬 Related Knowledge Artifacts

### 🟢 [!KNOWLEDGE] (Concepts)
- [concept-discovery](concept-discovery.md) : The method used to find them.
- m-h-knowledge-gap : Most dynamic concepts reside in this gap.

### 🔵 [!SUMMARY] (Summaries)
- alphazero-knowledge-gap : The seminal research.