---
title: Rank Decomposition
type: concept
tier: L1
origin: dream | 2026-05-18
---
# Rank Decomposition

Rank decomposition is a mathematical process where a matrix is represented as the product of two or more matrices of lower rank.

## Application in AI
In **[lora](lora.md)**, rank decomposition is used to approximate the weight updates $\Delta W$ as the product of two small matrices $A$ and $B$:
$$\Delta W = BA$$
This drastically reduces the number of trainable parameters while maintaining the model's capacity to learn task-specific patterns.