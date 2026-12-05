---
title: Means-Ends Analysis
type: concept
tier: L1
origin: dream | 2026-05-18
---

# Means-Ends Analysis (手段-目的分析)

**Means-Ends Analysis** is a conventional problem-solving heuristic where a solver works backward from a specific, desired goal. It involves identifying the differences between the current problem state and the goal, and establishing subgoals to resolve those differences using available operators.

## The Cognitive Mechanism
As modeled computationally in Sweller's landmark paper **[cognitive-load-during-problem-solving-effects-on-learning](../../summaries/noetic-science/cognitive-load-during-problem-solving-effects-on-learning.md)**, a means-ends strategy requires:
1. **Working Backward**: Solver maintains the overall goal in working memory while simultaneously searching for operators that can attain it.
2. **Subgoal Generation**: If no single operator can reach the goal, the solver sets up subgoals (unknown variables that must be calculated first), which are added as active statements in working memory.
3. **High Search Complexity**: The solver must continually evaluate multiple productions, match conditions, and track variables. 

## The Working Memory Toll
Because the solver must simultaneously maintain the primary goal, track multiple subgoals, evaluate equations, and compute numerical values, working memory capacity is completely exhausted. In Sweller's 3-step equation chaining simulation, the conventional group required:
- **4 active productions** (vs. 1 for nonspecific goal)
- **5 cycles** to solution (vs. 3)
- **29 conditions matched** (vs. 17)
- **Peak working memory load of 16** (vs. 14)

## Incompatibility with Learning
Since working memory has a fixed capacity and is fully occupied by the search mechanics of means-ends analysis, no cognitive resources are available for **[schema-acquisition](schema-acquisition.md)**. The solver successfully attains the goal (solves the problem) but learns very little about the structural relationships of the variables, retarding the development of expertise.

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [john-sweller](../../entities/people/john-sweller.md)
> - **Concepts**: [cognitive-load-theory](cognitive-load-theory.md) | [schema-acquisition](schema-acquisition.md) | [nonspecific-goal-strategy](nonspecific-goal-strategy.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [cognitive-load-during-problem-solving-effects-on-learning](../../summaries/noetic-science/cognitive-load-during-problem-solving-effects-on-learning.md)