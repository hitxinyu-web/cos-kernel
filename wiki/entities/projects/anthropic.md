---
title: "Anthropic"
type: "organization"
origin: "ingest | raw/clippings/2026/07/18/effective-context-engineering-for-ai-agents.md"
tier: "L1"
category: "projects"
---

# Anthropic

> [!NOTE]
> **Anthropic** is an AI safety and research public benefit corporation founded in 2021 by former OpenAI leaders Dario and Daniela Amodei. It focuses on the development of reliable, interpretable, and steerable AI systems.

## Key Projects & Engineering Contributions

*   **Claude Family**: Developed the Claude series of language models (Claude 3, Claude 3.5, Claude 4.5), notable for long context window sizes and advanced reasoning.
*   **Constitutional AI**: Pioneered the practice of training models using a set of rules (a constitution) to guide safety and alignment without relying solely on RLHF.
*   **Developer Tooling & Protocols**:
    *   **Model Context Protocol (MCP)**: An open-source protocol allowing LLMs to read/write data from external applications and database schemas.
    *   **[claude-code](claude-code.md)**: An autonomous agent operating via a CLI tool, utilizing progressive disclosure and dynamic context compaction.
    *   **claude-desktop**: Official desktop client supporting Third-Party Inference (3P) Gateway mode and `thinking.type="adaptive"` + `output_config.effort` .
*   **Context Engineering & Memory Platforms**:
    *   Released Beta memory APIs supporting BPE compaction, structured notes management, and tool output pruning.
    *   **[claude-managed-agents](claude-managed-agents.md)**: Provides hosted versioned memory stores, dynamic multi-agent workflows, **[agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md)**, and the `knowledge-wiki` quickstart for **[dynamic-workflow-wiki-compilation](../../concepts/behavioral-science/dynamic-workflow-wiki-compilation.md)**.

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes
> - **Concepts**: [context-engineering](../../concepts/behavioral-science/context-engineering.md) | [context-rot](../../concepts/behavioral-science/context-rot.md) | [compaction](../../concepts/behavioral-science/compaction.md) | [structured-note-taking](../../concepts/behavioral-science/structured-note-taking.md) | [self-attention-mechanism](../../concepts/behavioral-science/self-attention-mechanism.md) | [agent-memory](../../concepts/behavioral-science/agent-memory.md) | [agent-dreaming](../../concepts/behavioral-science/agent-dreaming.md) | [dynamic-workflow-wiki-compilation](../../concepts/behavioral-science/dynamic-workflow-wiki-compilation.md)
> - **Entities**: [google](google.md) | [openai](openai.md) | [lance-martin](../people/lance-martin.md) | [claude-managed-agents](claude-managed-agents.md) | [claude-code](claude-code.md)
> 
> [!SUMMARY] 📈 Tiers
> - **L2 Summaries**: [effective-context-engineering-for-ai-agents](../../summaries/behavioral-science/effective-context-engineering-for-ai-agents.md) | [harness-design-long-running-apps](../../summaries/behavioral-science/harness-design-long-running-apps.md) | [components-of-agent-memory](../../summaries/behavioral-science/components-of-agent-memory.md) | [claude-knowledge-wiki-quickstart](../../summaries/behavioral-science/claude-knowledge-wiki-quickstart.md)