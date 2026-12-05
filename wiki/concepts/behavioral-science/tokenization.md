---
title: "Tokenization"
type: "concept"
tier: "L1"
tags:
  - preprocessing
  - algorithms
  - behavioral-science
origin: "ingest | raw/clippings/2026/07/18/what-are-tokens-and-how-to-count-them.md"
---

# Tokenization

> [!NOTE]
> **Tokenization** is the preprocessing pipeline that segments raw text strings into sequences of discrete subwords, words, or characters (called **[tokens](tokens.md)**), mapping each segment to a corresponding numerical ID in a predefined vocabulary. It is the interface between textual strings and neural networks.

## 🛠️ Tokenization Algorithms

Different architectures utilize different tokenization strategies to build their vocabularies:
*   **Byte Pair Encoding (BPE)**: The primary algorithm used by OpenAI's GPT models (via **[tiktoken](tiktoken.md)**). BPE begins with character-level units and iteratively merges the most frequent byte pairs in a training corpus to create subword tokens.
*   **WordPiece**: Similar to BPE but selects merges based on maximum likelihood of training data (used by BERT).
*   **Unigram**: Formulates tokenization as an optimization problem, starting with a large vocabulary and pruning least-likely subwords (used in SentencePiece).

## ⚙️ Key Operational Properties

Tokenization is highly context-dependent, introducing significant formatting sensitivities:

### 1. Spacing Dependencies
Tokenizers do not strip spaces; they incorporate them into the tokens.
*   ` red` (with a leading space) $\to$ Token ID `2266`
*   `red` (no space, lowercase) $\to$ Token ID `7738` (if uppercase at start) or other variants.

### 2. Casing Dependencies
Casing changes the byte sequence, producing distinct IDs.
*   ` red` (lowercase, space) $\to$ Token ID `2266`
*   ` Red` (uppercase, space) $\to$ Token ID `2297`

### 3. Positional Dependencies
The location of a word within a sentence affects how it is tokenized. A word at the beginning of a prompt lacks a preceding space, yielding a different token structure than the same word placed in the middle of a sentence.

## ⚠️ Downstream Cognitive Limitations

Because language models read tokens rather than raw characters, tokenization introduces several behavioral quirks:
*   **Character Blindness**: Models struggle with character-level tasks (e.g., counting letters in a word, spelling backwards, solving anagrams) because they perceive the word as a unified subword token ID rather than individual characters.
*   **Prompt Formatting Fragility**: Adding or omitting a trailing space at the end of a prompt can alter the final token ID, shifting the model's internal hidden states and potentially altering generation quality.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [tokens](tokens.md) | [tiktoken](tiktoken.md) | [transformer-architecture](transformer-architecture.md) | [self-attention-mechanism](self-attention-mechanism.md)
> - **Entities**: [openai](../../entities/projects/openai.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [what-are-tokens-and-how-to-count-them](../../summaries/behavioral-science/what-are-tokens-and-how-to-count-them.md)