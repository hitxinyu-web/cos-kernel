---
title: Context Caching
type: concept
tier: L1
origin: dream | 2026-05-18
---
# Context Caching

Context caching is a feature in large language models (such as Gemini 1.5) that allows the system to store and reuse the hidden states of a large context prefix (e.g., millions of tokens) across multiple requests.

## Strategic Importance
In the **[neural-interface-as-hippocampal-adapter](../../syntheses/noetic-science/neural-interface-as-hippocampal-adapter.md)** model, context caching acts as a **Virtual Hippocampus** for closed-source models. It allows a specific "Interactive Schema" (rendered via HTML/Neural Artifacts) to remain "frozen" in the model's immediate memory, enabling low-latency, task-specific behavior that mimics the efficiency of a **[lora](../behavioral-science/lora.md)** adapter.

## Relationship to Adaptation
By caching the context of previous interactions and "demonstrations," the model performs **[implicit-fine-tuning](../behavioral-science/implicit-fine-tuning.md)** on every subsequent query without the computational overhead of re-processing the entire history.