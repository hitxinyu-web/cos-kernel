---
title: PEFT (Parameter-Efficient Fine-Tuning)
type: concept
tier: L1
origin: dream | 2026-05-18
---
# PEFT (Parameter-Efficient Fine-Tuning)

PEFT is a family of techniques designed to adapt large pre-trained models to downstream tasks by only updating a small subset of the model's parameters.

## Core Strategies
- **Adapters**: Inserting small bottleneck layers between existing layers.
- **Prefix Tuning**: Optimizing continuous prompt prefixes.
- **Reparametrization**: Like [lora](lora.md), which uses low-rank updates.
- **Selective Tuning**: Updating only specific layers or bias vectors (BitFit).

## Goal
To reduce the computational and storage costs of model adaptation while maintaining or improving performance compared to full fine-tuning.