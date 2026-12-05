---
title: Meta-Optimization
type: concept
tier: L1
origin: dream | 2026-05-18
---
# Meta-Optimization

Meta-optimization is the process by which a model uses its own forward computation layers to perform an optimization task on itself or on provided data.

## In-Context Learning
In the context of LLMs, the model acts as a **Meta-Optimizer** that:
1.  Consumes demonstrations.
2.  Produces **meta-gradients**.
3.  Applies these gradients via the attention mechanism to generate a task-specific output.

## References
- **[why-can-gpt-learn-in-context](../../summaries/behavioral-science/why-can-gpt-learn-in-context.md)**: Foundational theory linking attention to gradient descent.