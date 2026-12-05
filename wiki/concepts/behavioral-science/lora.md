---
title: LoRA (Low-Rank Adaptation)
type: concept
tier: L1
origin: dream | 2026-05-18
---
# LoRA (Low-Rank Adaptation)

LoRA is a technique for fine-tuning large language models by adding small, trainable matrices to the model's existing layers while keeping the original weights frozen.

## Technical Definition
For a weight matrix $W_0$, the adaptation is defined as:
$$W = W_0 + BA$$
where $A$ and $B$ are low-rank matrices. This allows for a massive reduction in the number of parameters that need to be trained and stored.

## Key Benefits
- **Zero Latency**: Trained matrices can be merged with the base model weights.
- **VRAM Savings**: Reduces memory requirements by avoiding optimizer state storage for frozen weights.
- **Portability**: Task-specific "adapters" are extremely small (megabytes vs gigabytes).

## Origin
Proposed by Microsoft researchers in [lora-low-rank-adaptation-of-large-language-models](../../summaries/behavioral-science/lora-low-rank-adaptation-of-large-language-models.md).