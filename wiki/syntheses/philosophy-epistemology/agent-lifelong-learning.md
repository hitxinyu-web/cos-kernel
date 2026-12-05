---
title: 代理人终身学习与自我迭代：以 LLM-Wiki 为认知脚手架
date: 2026-04-07
type: synthesis
level: L3
tags:
- synthesis
- ai-agents
- lifelong-learning
- self-evolution
- llm-wiki
tier: L3
origin: "dream | 2026-05-18"
updated_at: "2026-12-05"
---
# 🤖 代理人终身学习与自我迭代：以 LLM-Wiki 为认知脚手架

> [!SUMMARY]
> 本综述将 **[LLM-Wiki 架构](../../summaries/philosophy-epistemology/llm-wiki.md)** 的工程实践、**[自我进化代理人 4-W 理论框架](../../summaries/behavioral-science/self-evolving-agents-survey.md)**、**AlphaZero 知识差与可教性判据** 以及 **[无权重推理纪律](../../summaries/noetic-science/llm-wiki-synthesis-session.md)** 进行深度交叉。我们论证：LLM-Wiki 是 AI 代理人实现“上下文进化（Context Evolution）”与“可控架构治理”的非参数化 **[认知脚手架](../../concepts/philosophy-epistemology/cognitive-scaffold.md)**，在避免权重微调灾难性遗忘的同时实现跨会话认知复利。

## 🗺️ 进化机制的结构映射 (Evolutionary Mapping)
```mermaid
graph TD
    subgraph Self_Evolving_Theory [自我进化理论: The 4-W Framework]
        What["What: 进化位点<br/>Context / Tools / Architecture"]
        When["When: 进化时机<br/>Intra / Inter-test-time"]
        How["How: 进化方法<br/>经验记忆 / 负反馈 / 可教性检验"]
    end

    subgraph LLM_Wiki_Practice [Cognitive OS v2.1 工程实践]
        Nodes["Nodes: L1 Concepts + L2 Atoms + L3"]
        Ops["Ops: Ingest / Query / Dream / Lint"]
        Gov["Governance: Locked GEMINI.md +<br/>Carbon Propose-Only Sign-off"]
    end

    What -. 物理载体 .-> Nodes
    When -. 触发时机 .-> Ops
    How -. 负反馈与防漂移 .-> Gov

    Ops_I["Ingest & Dream: 写入/巩固"] -->|Inter-test| Nodes
    Ops_Q["Query & Socratic: 即时检索"] -->|Intra-test| Nodes
    Ops_L["Lint & Audit: 免疫剪枝/提案"] -->|碳基审批| Gov
```

---

## 🪐 1. 进化位点的物理降维 (What to Evolve)

依据 [self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md) 的 4-W 框架，代理人进化涵盖 **Models、Context、Tools、Architecture** 四大位点（[self-evolution-loci](../../concepts/philosophy-epistemology/self-evolution-loci.md)）。LLM-Wiki 将昂贵且高风险的权重更新降维为非参数化的上下文与白盒规则演化：

- **记忆的持久化外置**：不再依赖微调记住新事实，而是把上下文结构化为具备 `origin` 溯源的 Markdown 实体、概念与预测原子（[knowledge-persistence](../../concepts/philosophy-epistemology/knowledge-persistence.md)），并以 [无权重推理与强制节点遍历](../../concepts/philosophy-epistemology/lineage-purity.md) 抑制参数幻觉（[llm-wiki-synthesis-session](../../summaries/noetic-science/llm-wiki-synthesis-session.md)）。
- **工具与技能沉淀**：对照 [Voyager](../../entities/ai-agents/voyager-agent.md) 在动作域积累可执行技能库，Cognitive OS 在知识域沉淀了 `.agents/skills/` 技能与确定性脚本（`lint.py`、`fact_sweep.py`、`audit-engine.py`）。

## 🔄 2. 跨时态的工程闭环 (When & How to Evolve)

1. **测试间进化（Inter-test-time）= `/wiki-ingest` + `/wiki-dream`**：任务或阅读结束后，将 `raw/` 编译为含预测原子的 L2 摘要并执行涟漪更新；在离线周期执行双引擎重放（向后核验 + 向前涌现）沉淀 L3 综述。
2. **测试中进化（Intra-test-time）= `Query` + `/wiki-socratic`**：在回答复杂问题时先读注入热记忆与 `wiki/index.md` 顶层地图，再沿 L3 综述（如 [llm-wiki-synthesis](llm-wiki-synthesis.md)）即时矫正推理路径，并将高价值推演回写为新 L3 节点。
3. **负反馈驱动（Reward-based）= `/wiki-lint` 23 项免疫审计**：定期扫描断链、孤儿节点、过期综述、压缩率失真与预算超限，形成确定性负反馈闭环（对应 [self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md) 的合规安全围栏）。
4. **主动知识发现（Active Discovery）= 桥接 $M \setminus H$ 鸿沟与可教性过滤**：依据 alphazero-knowledge-gap，机器表征中存在尚未人类概念化的规律（m-h-knowledge-gap），需通过 [concept-discovery](../../concepts/noetic-science/concept-discovery.md) 与 [dynamic-concepts](../../concepts/noetic-science/dynamic-concepts.md) 捕获，并以**可教性判据**检验——若一篇新 L3 综述无法提升后续跨会话检索与推理效率，即属无效概念应予剪枝；同时以 [halting-policy](../../concepts/philosophy-epistemology/halting-policy.md)（[fixed-point-consolidation](../../concepts/philosophy-epistemology/fixed-point-consolidation.md)）防止梦境碰撞无限发散。

## ⚡ 3. “架构进化”的治理修正：从自动改写到碳基主权非对称回滚

在 [self-evolution-loci](../../concepts/philosophy-epistemology/self-evolution-loci.md) 四支柱中，“架构（Architecture）进化”难度最高也最具漂移风险：

- **早期探索的边界修正**：早期构想曾探索在 `Lint` 周期中允许 Agent 直接反向修改 `GEMINI.md` 以实现“架构自重写”（*was exploratory design until 2026-11-22*）。然而实践与安全审计表明，允许 Agent 在常规代谢周期中直接修改自身宪法极易引入提示注入污染与目标漂移。
- **Cognitive OS v2.1 治理法则（as-of: 2026-12-05）**：现行宪法（[GEMINI](../../../GEMINI.md) §2.5 & §7）对 `GEMINI.md` 实施 SHA-256 `schema.lock` 只读保护——常规 `ingest / dream / query` 严禁改写宪法；当 `lint` 或概念发现暴露系统性摩擦时，硅基 Agent **仅可提出书面提案（propose-only）**，经碳基人类在 Visual Ingest Auditor 中批准后方可更新并重新加锁。
- **非对称回滚与负知识复利**：借鉴 [asymmetric-rollback-skill-evolution](../../concepts/behavioral-science/asymmetric-rollback-skill-evolution.md)，若某次技能、脚本或 Schema 演进被回滚或否决，可执行规则回退，但失败假设与根因永久记入 `wiki/maintenance/skill-impact.md`（[negative-knowledge-ledger](../../concepts/behavioral-science/negative-knowledge-ledger.md)），确保代理人的终身学习既积累正面洞见，也永久固化反面教训。

## 🧬 4. 终极推演：受治理的外置新皮层

在 [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md)、[self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md) 与碳硅共治宪法的交汇处，LLM-Wiki 超越了“外置存储”，演化为一个**白盒、可审计、可非对称回滚的终身学习认知脚手架**——使代理人能力随外部结构化拓扑与负知识账本同步复利，而不再受困于静态参数窗口（进一步的三极架构综合详见 [compiled-wiki-tri-pole-architecture-synthesis](../behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)）。

---
### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Entities**: [andrej-karpathy](../../entities/people/andrej-karpathy.md) | [voyager-agent](../../entities/ai-agents/voyager-agent.md)
> - **Concepts**: [wiki-architecture](../../concepts/philosophy-epistemology/wiki-architecture.md) | [operations-workflow](../../concepts/philosophy-epistemology/operations-workflow.md) | [knowledge-persistence](../../concepts/philosophy-epistemology/knowledge-persistence.md) | [self-evolution-loci](../../concepts/philosophy-epistemology/self-evolution-loci.md) | [concept-discovery](../../concepts/noetic-science/concept-discovery.md) | [dynamic-concepts](../../concepts/noetic-science/dynamic-concepts.md) | [lineage-purity](../../concepts/philosophy-epistemology/lineage-purity.md) | [cognitive-scaffold](../../concepts/philosophy-epistemology/cognitive-scaffold.md) | [halting-policy](../../concepts/philosophy-epistemology/halting-policy.md) | [fixed-point-consolidation](../../concepts/philosophy-epistemology/fixed-point-consolidation.md) | [negative-knowledge-ledger](../../concepts/behavioral-science/negative-knowledge-ledger.md) | [asymmetric-rollback-skill-evolution](../../concepts/behavioral-science/asymmetric-rollback-skill-evolution.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [llm-wiki](../../summaries/philosophy-epistemology/llm-wiki.md) | [self-evolving-agents-survey](../../summaries/behavioral-science/self-evolving-agents-survey.md) | [llm-wiki-synthesis-session](../../summaries/noetic-science/llm-wiki-synthesis-session.md)
> - **L3 Syntheses**: [llm-wiki-synthesis](llm-wiki-synthesis.md) | [compiled-wiki-tri-pole-architecture-synthesis](../behavioral-science/compiled-wiki-tri-pole-architecture-synthesis.md)