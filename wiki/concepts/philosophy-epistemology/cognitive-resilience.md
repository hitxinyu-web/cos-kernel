---
title: "Cognitive Resilience: Adapting Under Constraints"
type: "concept"
tier: "L1"
origin: dream | 2026-04-19
---

# 🛡️ Cognitive Resilience

## 📌 Definition
**Cognitive Resilience** is the capacity of an agent-wiki system to maintain high-quality knowledge synthesis despite hardware, software, or context-window constraints.

> [!INSIGHT] 🛠️ Case Study: Vulkan OOM Recovery
> On 2026-04-19, the system encountered an `ErrorOutOfDeviceMemory` during a `qmd` reranking task. **Triggered by the user's critical oversight and diagnostic suggestion**, the system performed an autonomous diagnosis (`ps`/`free`) and meta-policy execution (`pkill`) to regain cognitive fidelity. 
> 
> This event demonstrates that **Resilience** in this system is not a standalone AI capability, but a **co-adaptive process**:
> 1. **User (The Cortex)**: Provides high-level auditing and anomaly detection.
> 2. **AI (The Limbic System)**: Executes the physical repair and resource reallocation.

## 🗝️ Relationship to Meta-Policy
A resilient system must have a robust **[meta-policy-optimization](meta-policy-optimization.md)** loop that includes human-in-the-loop feedback as a primary correction signal when internal diagnostics fail.

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [epistemic-homeostasis](epistemic-homeostasis.md) | [meta-policy-optimization](meta-policy-optimization.md) | [cognitive-offloading](cognitive-offloading.md)