---
title: Intrinsic Rank
type: concept
tier: L1
origin: dream | 2026-05-18
---
# Intrinsic Rank

Intrinsic rank is the hypothesis that the significant changes required to adapt a large pre-trained model to a specific downstream task reside in a subspace of much lower dimension than the original parameter space.

## Relationship to [lora](lora.md)
[lora](lora.md) leverages this property by constraining the weight updates to a low-rank decomposition. Empirical results suggest that for many tasks, a rank as low as $r=1$ or $r=2$ is sufficient to capture the necessary adaptation logic.

## Implications
The existence of a low intrinsic rank suggests that pre-trained models are highly over-parametrized for specific tasks, and that most of the "knowledge" required for a task is already present but needs specific amplification.