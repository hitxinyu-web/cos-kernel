---
title: "Chain-of-Thought Prompting"
type: "concept"
tier: "L1"
tags:
  - cognitive-modeling
  - prompting-techniques
  - behavioral-science
origin: "ingest | raw/papers/2022/10/06/react-synergizing-reasoning-and-acting.md"
---

# Chain-of-Thought Prompting

> [!NOTE]
> **Chain-of-Thought (CoT) Prompting** is an in-context learning technique that elicits multi-step logical reasoning in large language models by prompting them to generate a sequence of intermediate thoughts before producing the final answer.

## Core Mechanism

CoT prompting structures the LLM output into a series of logical steps, allowing the model to allocate more compute (in the form of tokens) to complex problem solving:
```
[Input Question] ---> [LLM] ---> [Intermediate Reason Steps (Thoughts)] ---> [Final Answer]
```

By showing the model a few examples containing intermediate reasoning paths, the model learns to output its own step-by-step rationales, improving performance on multi-hop question answering, math word problems, and symbolic reasoning.

## Strategic Limitations (Parametric Bottleneck)

While highly effective for pure reasoning tasks, CoT suffers from severe limitations when applied to real-world or knowledge-intensive scenarios, as analyzed in the [ReAct paper](../../summaries/behavioral-science/react-synergizing-reasoning-and-acting.md):

1.  **Static Black Box**: CoT operates purely in a closed loop based on the model's internal parametric weights. It cannot interact with the external world or fetch real-time information.
2.  **Fact Hallucination**: Without external grounding, the model is prone to generating fabricated facts or incorrect associations in its reasoning steps (responsible for **56%** of CoT failure cases on HotpotQA).
3.  **Error Propagation**: A single factual or logical error generated in an early step cascades down the chain, making it almost impossible for the model to self-correct and arrive at the correct final answer.

## Advanced Extensions

*   **Self-Consistency (CoT-SC)**: Samples multiple reasoning chains (e.g. 21 samples) with high decoding temperature and performs majority voting on the final answers. While CoT-SC significantly improves robustness, it does not solve the fundamental lack of external grounding.
*   **ReAct Integration**: By interleaving CoT-style thoughts with external actions, the agent can ground its reasoning steps in external observations, resolving the hallucination bottleneck.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [react-agent-architecture](react-agent-architecture.md) | [reasoning-trace](reasoning-trace.md) | [action-generation](action-generation.md) | [inferential-reasoning](../philosophy-epistemology/inferential-reasoning.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [shunyu-yao](../../entities/people/shunyu-yao.md) | [karthik-narasimhan](../../entities/people/karthik-narasimhan.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [react-synergizing-reasoning-and-acting](../../summaries/behavioral-science/react-synergizing-reasoning-and-acting.md)