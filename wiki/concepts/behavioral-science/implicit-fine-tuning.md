---
title: Implicit Fine-Tuning
type: concept
tier: L1
origin: dream | 2026-05-18
---
# Implicit Fine-Tuning

Implicit fine-tuning refers to the process where a large language model adapts its behavior to a specific task during inference (In-Context Learning), without any physical update to its stored weights.

## Mechanism
According to **[why-can-gpt-learn-in-context](../../summaries/behavioral-science/why-can-gpt-learn-in-context.md)**, the Transformer's attention mechanism performs a mathematical operation dual to gradient descent. By treating the demonstration examples as "training data," the model generates **meta-gradients** that re-orient its attention output, effectively simulating a fine-tuned state within the context window.

## Significance
This concept explains why models like GPT-4 or Gemini can "learn" new rules or patterns instantly. It bridges the gap between static model weights and dynamic, adaptive intelligence.