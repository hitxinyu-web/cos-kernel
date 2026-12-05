---
title: "Retrieval-Augmented Generation"
type: "concept"
tier: "L1"
tags:
  - rag-architecture
  - information-retrieval
  - behavioral-science
origin: "ingest | raw/papers/2023/07/10/lost-in-the-middle-how-language-models-use-long-contexts.md"
---

# Retrieval-Augmented Generation (RAG)

> [!NOTE]
> **Retrieval-Augmented Generation (RAG)** is a design pattern that integrates an external retrieval system (e.g., vector search) with a generative language model. By fetching relevant documents and prepending them to the user query, RAG grounds model answers in fact, reducing hallucinations and avoiding the need for continuous model retraining.

## Core Architecture

A RAG pipeline is divided into three sequential steps:
```
[User Query] ──► [1. Retriever (Vector DB/Search)] ──► [Top-K Documents]
                                                             │
                                                             ▼
[Final Output] ◄── [3. Generator (LLM Reader)] ◄── [2. Prompt Constructor]
```

1.  **Retriever**: Matches the user query against an indexed document repository (using embeddings, BM25, or hybrid search) to return the top-$k$ documents.
2.  **Prompt Constructor**: Formats the retrieved documents and the original query into a unified context window.
3.  **Generator (Reader)**: The LLM reads the constructed context and generates a grounded response.

## The Context Trade-Off: The RAG Dilemma

RAG systems face a fundamental optimization conflict between retriever recall and reader accuracy:
*   **The Pull for More (Recall)**: Developers are tempted to retrieve a high number of documents (high $k$, e.g., $k=50$) to ensure that the factual answer is successfully captured in the context window.
*   **The Pull for Less (Lost in the Middle)**: As $k$ increases, the context length grows. This triggers the **[lost-in-the-middle effect](lost-in-the-middle-effect.md)** (a **[U-shaped performance curve](u-shaped-performance-curve.md)**), where the reader LLM fails to locate target facts placed in the middle of the distractor documents, degrading overall accuracy.
*   **Result**: Performance saturates or declines before optimal retriever recall is translated into final answer accuracy.

## Optimizing the RAG Pipeline

*   **Reranking**: Using secondary models (e.g., cross-encoders) to re-order the retrieved documents, placing the absolute highest-scoring documents at the beginning and end of the context (sandwiching).
*   **Chunk Summarization**: Compacting long passages into high-density summaries to minimize token length.
*   **Metadata Filtering**: Applying strict categorical or temporal filters prior to vector search to reduce the number of distractor candidates.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [lost-in-the-middle-effect](lost-in-the-middle-effect.md) | [u-shaped-performance-curve](u-shaped-performance-curve.md) | [primacy-recency-bias-in-llms](primacy-recency-bias-in-llms.md) | [transformer-architecture](transformer-architecture.md) | [self-attention-mechanism](self-attention-mechanism.md)
> - **Entities**: [nelson-f-liu](../../entities/people/nelson-f-liu.md) | [percy-liang](../../entities/people/percy-liang.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [lost-in-the-middle-how-language-models-use-long-contexts](../../summaries/behavioral-science/lost-in-the-middle-how-language-models-use-long-contexts.md) | [react-synergizing-reasoning-and-acting](../../summaries/behavioral-science/react-synergizing-reasoning-and-acting.md)