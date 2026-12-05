---
title: "Action Generation in LLMs"
type: "concept"
tier: "L1"
tags:
  - reinforcement-learning
  - decision-making
  - agentic-systems
origin: "ingest | raw/papers/2022/10/06/react-synergizing-reasoning-and-acting.md"
---

# Action Generation in LLMs

> [!NOTE]
> **Action Generation** refers to the execution layer of an LLM agent, where the model outputs discrete or continuous actions from a defined environment action space $\mathcal{A}$ to interact with its surroundings. Unlike internal reasoning traces, actions alter the environment state and trigger feedback in the form of observations.

## Mathematical Formulation

In interactive environment tasks, the agent generates actions sequentially:
1.  **Context History ($c_t$)**: The accumulated sequence of previous observations, actions, and thoughts up to time $t$:
    $$c_t = (o_1, a_1, \dots, o_{t-1}, a_{t-1}, o_t)$$
2.  **Policy ($\pi(a_t|c_t)$)**: The probability distribution over possible actions $a_t \in \mathcal{A}$ predicted by the language model given the context $c_t$:
    $$a_t \sim \pi(a_t | c_t)$$

## Examples of Action Spaces

Different environments define distinct action spaces:
*   **Knowledge API Space (Wikipedia)**:
    *   `search[entity]`: Retrieves the first 5 sentences of a Wikipedia page.
    *   `lookup[string]`: Performs in-page search (Ctrl+F), returning the next sentence containing `string`.
    *   `finish[answer]`: Ends the episode and returns the final prediction.
*   **Embodied Text Spaces (ALFWorld)**:
    *   `go to [location]`, `take [object]`, `clean [object] with [tool]`, `put [object] in/on [container]`.
*   **E-Commerce Web Space (WebShop)**:
    *   `search[keyword]`, `click[element]`, `click[Buy Now]`.

## Limitations of Pure Action Generation (Act-Only)

When LLM agents generate actions without intermediate reasoning traces (the **Act-Only** baseline):
1.  **Implicit Context-to-Action Mapping**: Directly mapping long observation histories to the next action is highly implicit, making it difficult for models to perform multi-step planning or reasoning (e.g. arithmetic or deductive logic).
2.  **Lack of State Tracking**: Agents easily lose track of the global goal and get stuck in repetitive action loops when the environment provides noisy or incomplete feedback.
3.  **No Exception Handling**: The model cannot explicitly rationalize why an action failed (e.g. "I don't have salt, so let me find an alternative") and is prone to repeating failing actions.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [react-agent-architecture](react-agent-architecture.md) | [reasoning-trace](reasoning-trace.md) | [chain-of-thought-prompting](chain-of-thought-prompting.md) | [inferential-reasoning](../philosophy-epistemology/inferential-reasoning.md) | [interleaved-interaction-policy](../philosophy-epistemology/interleaved-interaction-policy.md)
> - **Entities**: [shunyu-yao](../../entities/people/shunyu-yao.md) | [karthik-narasimhan](../../entities/people/karthik-narasimhan.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [react-synergizing-reasoning-and-acting](../../summaries/behavioral-science/react-synergizing-reasoning-and-acting.md)