---
title: "LLM Hallucination"
type: "concept"
tier: "L1"
tags:
  - llm-hallucination
  - factuality
  - behavioral-science
origin: "ingest | raw/papers/2023/09/03/sirens-song-llm-hallucination-survey.md | raw/papers/2025/09/04/why-language-models-hallucinate.md"
---

# LLM Hallucination

> [!VISUAL] 🌐 [Agent Fundamentals Training · Hallucination Quiz](../../../visuals/behavioral-science/2026/07/19/agent-fundamentals-training/index.html)

> [!NOTE]
> **LLM Hallucination** refers to the phenomenon where large language models generate plausible-sounding but factually incorrect, self-contradictory, or instruction-deviating outputs.

---

## 🧭 Taxonomy of Hallucinations

Hallucinations are classified into three distinct categories based on their relation to the source context and world facts:

### 1. Input-Conflicting Hallucination
*   **Definition**: Generated content deviates from or contradicts task instructions or source inputs provided by the user.
*   **Examples**: During summarizing, the model incorrectly changes a person's name (e.g. Hill $\rightarrow$ Lucas) or invents external details not present in the reference paragraphs.

### 2. Context-Conflicting Hallucination
*   **Definition**: Generated content contradicts previously generated statements within the same session.
*   **Examples**: The model introduces a character as "Silver" in the first paragraph but refers to them as "Stern" later in the conversation, losing long-term consistency.

### 3. Fact-Conflicting Hallucination
*   **Definition**: Generated content contradicts established world knowledge or is entirely unverifiable.
*   **Examples**: Generating incorrect historical facts, fabricating citations, or attributing wrong parentage to historical figures (e.g., claiming Queen Urraca of Castile was Afonso II's mother instead of Dulce Berenguer of Barcelona).

---

## 📐 Computational Learning Theory & Statistical Bounds

Beyond empirical taxonomy, recent work from OpenAI frames hallucinations through the lens of computational learning theory, establishing that they arise due to natural statistical pressures and misaligned evaluations:

### 1. The Is-It-Valid (IIV) Bound
Generative validation is mathematically harder than binary classification. Converting any generative model $\hat{p}$ to an **[is-it-valid](is-it-valid.md)** classifier yields a lower bound on its generative error rate ($\operatorname{err}$):

$$\operatorname{err} \geq 2 \cdot \operatorname{err}_{\mathrm{iiv}} - \frac{\max_c |{\mathcal{V}}_c|}{\min_c |{\mathcal{E}}_c|} - \delta$$

Where $\operatorname{err}_{\mathrm{iiv}}$ is the binary misclassification rate of distinguishing valid facts from errors, showing that if validity classification is imperfect, hallucinations are guaranteed to emerge.

### 2. The Singleton Rate (Turing Missing Mass)
For arbitrary facts lacking learnable patterns (e.g., specific birthdays), generative error is lower-bounded by the **singleton rate ($\operatorname{sr}$)**—the fraction of facts appearing exactly once in the training corpus. Intuitively, singletons represent Turing's "missing-mass" estimator, estimating the probability mass of unseen events.

### 3. The "Test-Taking Mode" Alignment Failure
During post-training, models are optimized to maximize score on benchmarks (like GPQA, SWE-bench) that employ binary 0-1 grading. Since these rubrics award 0 points for both incorrect guesses and honest "I don't know" (IDK) responses, guessing is always optimal over abstention:

$${\mathcal{A}}_{c} \cap \operatorname*{arg\,max}_{r\in{\mathcal{R}}_{c}} \operatorname*{\mathbb{E}}[g_{c}(r)] = \emptyset$$

This forces models to act in "test-taking mode," penalizing **[uncertainty-calibration](uncertainty-calibration.md)** and rewarding overconfident bluffs.

---

## 🔬 Primary Causes of Hallucination

Hallucinations are not simple bugs; they are structural byproducts of the model lifecycle:
1.  **Noise in Pre-training Data**: Trillions of web tokens inevitably contain outdated, fabricated, or biased facts, which the model internalizes. Ontological torque is particularly high for low-frequency "torso" and "tail" facts.
2.  **Model Overconfidence (Capacity Parity)**: Entropies for correct and incorrect answers can be highly similar in large models. The model exhibits identical confidence (or high certainty) when fabricating incorrect statements.
3.  **Misalignment in Tuning**: Forcing models to answer instruction prompts on subjects they did not acquire in pre-training forces them to generate hallucinations. RLHF also rewards *sycophancy*—favoring user preferences or beliefs over factual truth.
4.  **Autoregressive Snowballing**: LLMs generate text token-by-token. Early local prediction mistakes compound, and the model will deliberately generate subsequent hallucinations to maintain consistency with its prior errors.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [is-it-valid](is-it-valid.md) | [uncertainty-calibration](uncertainty-calibration.md) | [hallucination-mitigation](hallucination-mitigation.md) | [self-evaluation](self-evaluation.md) | [retrieval-augmented-generation](retrieval-augmented-generation.md) | [kv-cache](kv-cache.md) | [context-rot](context-rot.md) | [compaction](compaction.md)
> - **Entities**: [adam-tauman-kalai](../../entities/people/adam-tauman-kalai.md) | [leyang-cui](../../entities/people/leyang-cui.md) | [tencent-ai-lab](../../entities/projects/tencent-ai-lab.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [why-language-models-hallucinate](../../summaries/behavioral-science/why-language-models-hallucinate.md) | [sirens-song-llm-hallucination-survey](../../summaries/behavioral-science/sirens-song-llm-hallucination-survey.md) | [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md)