---
title: LLM Wiki Pattern
source: `raw/clippings/2026/04/06/llm-wiki.md`
author:
- karpathy
date: 2026-04-06
type: summary
tags:
- knowledge-management
- llm
- wiki
- rag
tier: L2
origin: "ingest | raw/clippings/2026/04/06/llm-wiki.md"
---
# LLM Wiki Pattern

> [!NOTE]
> This page summarizes the core "LLM Wiki" idea proposed by [andrej-karpathy](../../entities/people/andrej-karpathy.md). It is considered the modern "AI-powered manifestation" of [vannevar-bush](../../entities/people/vannevar-bush.md)'s **Memex** (1945) vision.

## 💡 The Core Problem: RAG Statelessness
Most LLM applications treat retrieval as a "read-once" event. Each question forces the LLM to rediscover knowledge from raw sources, leading to:
- No accumulation of insights over time.
- Redundant reasoning on every query.
- Difficulty in synthesizing long-term or multi-document knowledge.

## 🏗️ The Proposed Solution: Persistent Wiki
Instead of raw retrieval, an LLM **incrementally builds and maintains a structured wiki**. This wiki acts as a persistent layer between raw sources and the user.

### 📐 Three-Layer Architecture
1. **Raw Sources**: Immutable source of truth (images, papers, articles).
2. **The Wiki**: LLM-maintained markdown files (summaries, entity pages, concepts).
3. **The Schema**: Meta-rules governing how the LLM operates (`GEMINI.md`).

## 🔄 Operations: The Lifecycle
- **Ingest**: Moving raw sources to structured paths, updating summaries, cross-referencing, and logging.
- **Query**: Synthesis across wiki pages, often creating new pages (compounding).
- **Lint**: Health-checks for contradictions, stale claims, and orphans.

## 🧭 Navigation Tools
- **`index.md`**: Content-oriented catalog (Entities, Concepts, Sources).
- **`log.md`**: Chronological record of all maintenance activities.

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Derivative Nodes (衍生节点)
> - **Entities**: [andrej-karpathy](../../entities/people/andrej-karpathy.md) | [vannevar-bush](../../entities/people/vannevar-bush.md)
> - **Concepts**: [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) | [operations-workflow](../../concepts/philosophy-epistemology/operations-workflow.md) | [knowledge-persistence](../../concepts/philosophy-epistemology/knowledge-persistence.md)

> [!SUMMARY] 📈 Upward Tiers (纵轴梯度)
> - **L3 Syntheses**: [llm-wiki-synthesis](../../syntheses/philosophy-epistemology/llm-wiki-synthesis.md)