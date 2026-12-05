---
title: Wiki Architecture
date: 2026-04-06
type: concept
tags:
- architecture
- knowledge-base
- structure
tier: L1
origin: dream | 2026-05-18
---
# Wiki Architecture

> [!IMPORTANT]
> The Wiki Architecture is a three-layer isolation model that ensures data integrity and high-focus knowledge synthesis.

## 🧱 The Three-Layer Model

### 1. Raw Sources (The Immutable Layer)
- **Role**: The foundational "Source of Truth".
- **Rule**: Never modified by the LLM. Only read for content.
- **Structure**: Hierarchical storage by Category and Date.
- **Path**: `raw/[Category]/[YYYY]/[MM]/[DD]/`

### 2. The Wiki (The Synthetic Layer)
- **Role**: The active "Mental Model" of the knowledge base.
- **Rule**: Entirely maintained and updated by the LLM.
- **Components**:
    - **Summaries**: Distilled insights from single sources.
    - **Entity Pages**: Dedicated notes for specific people, organizations, or projects.
    - **Concept Pages**: High-level frameworks, definitions, and mental models.
    - **Index**: A map for navigation.
    - **Log**: A record of evolution.
- **Path**: `wiki/` (pages, index.md, log.md)

### 3. The Schema (The Meta Layer)
- **Role**: The "Manifesto" and "Operational Handbook".
- **Rule**: Defines the conventions, taxonomies, and workflows.
- **Primary File**: `GEMINI.md`
- **Role in Interaction**: The LLM reads this first in every session to understand its "Persona" and "Rules of Conduct".

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [andrej-karpathy](../../entities/people/andrej-karpathy.md) | [vannevar-bush](../../entities/people/vannevar-bush.md)
> - **Concepts**: [wiki-architecture](wiki-architecture.md) | [operations-workflow](operations-workflow.md) | [knowledge-persistence](knowledge-persistence.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md)
> - **L3 Syntheses**: [llm-wiki-synthesis](../../syntheses/philosophy-epistemology/llm-wiki-synthesis.md)