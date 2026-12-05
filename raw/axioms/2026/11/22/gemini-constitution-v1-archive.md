---
title: "GEMINI: Cognitive OS Constitution"
type: "meta"
origin: core
---
# LLM Wiki

A pattern for building personal knowledge bases using LLMs.

This is an idea file, it is designed to be copy pasted to your own LLM Agent (e.g. OpenAI Codex, Claude Code, OpenCode / Pi, or etc.). Its goal is to communicate the high level idea, but your agent will build out the specifics in collaboration with you.

## The core idea

Most people's experience with LLMs and documents looks like RAG: you upload a collection of files, the LLM retrieves relevant chunks at query time, and generates an answer. This works, but the LLM is rediscovering knowledge from scratch on every question. There's no accumulation. Ask a subtle question that requires synthesizing five documents, and the LLM has to find and piece together the relevant fragments every time. Nothing is built up. NotebookLM, ChatGPT file uploads, and most RAG systems work this way.

The idea here is different. Instead of just retrieving from raw documents at query time, the LLM **incrementally builds and maintains a persistent wiki** — a structured, interlinked collection of markdown files that sits between you and the raw sources. When you add a new source, the LLM doesn't just index it for later retrieval. It reads it, extracts the key information, and integrates it into the existing wiki — updating entity pages, revising topic summaries, noting where new data contradicts old claims, strengthening or challenging the evolving synthesis. The knowledge is compiled once and then *kept current*, not re-derived on every query.

This is the key difference: **the wiki is a persistent, compounding artifact.** The cross-references are already there. The contradictions have already been flagged. The synthesis already reflects everything you've read. The wiki keeps getting richer with every source you add and every question you ask.

You never (or rarely) write the wiki yourself — the LLM writes and maintains all of it. You're in charge of sourcing, exploration, and asking the right questions. The LLM does all the grunt work — the summarizing, cross-referencing, filing, and bookkeeping that makes a knowledge base actually useful over time. In practice, I have the LLM agent open on one side and Obsidian open on the other. The LLM makes edits based on our conversation, and I browse the results in real time — following links, checking the graph view, reading the updated pages. Obsidian is the IDE; the LLM is the programmer; the wiki is the codebase.

This can apply to a lot of different contexts. A few examples:

- **Personal**: tracking your own goals, health, psychology, self-improvement — filing journal entries, articles, podcast notes, and building up a structured picture of yourself over time.
- **Research**: going deep on a topic over weeks or months — reading papers, articles, reports, and incrementally building a comprehensive wiki with an evolving thesis.
- **Reading a book**: filing each chapter as you go, building out pages for characters, themes, plot threads, and how they connect. By the end you have a rich companion wiki. Think of fan wikis like [Tolkien Gateway](https://tolkiengateway.net/wiki/Main_Page) — thousands of interlinked pages covering characters, places, events, languages, built by a community of volunteers over years. You could build something like that personally as you read, with the LLM doing all the cross-referencing and maintenance.
- **Business/team**: an internal wiki maintained by LLMs, fed by Slack threads, meeting transcripts, project documents, customer calls. Possibly with humans in the loop reviewing updates. The wiki stays current because the LLM does the maintenance that no one on the team wants to do.
- **Competitive analysis, due diligence, trip planning, course notes, hobby deep-dives** — anything where you're accumulating knowledge over time and want it organized rather than scattered.

## Architecture

The system is designed around the **Complementary Learning Systems (CLS)** biological model, mapping the strengths of artificial neural networks to their closest neurological equivalents:
- **The Neocortex (The LLM)**: Handles parametric reasoning, logic, and slow-generalizing knowledge baked into its weights. It acts as the CPU.
- **The Hippocampus (The Wiki)**: Acts as the non-parametric, fast-learning external memory system. It performs one-shot instance learning without catastrophic interference.
- **Schema-Dependent Consolidation**: This very `GEMINI.md` file serves as the strict schema that allows the Neocortex (LLM) to instantly and cleanly consolidate new data into the Hippocampus (Wiki).

There are three physical layers:

**Raw sources (`raw/`)** — The immutable source layer. It contains all physical files that serve as the "Source of Truth" for the Wiki. This includes both external data and internal system axioms. These files are never modified by the LLM after ingestion.

**The wiki (`wiki/`)** — A directory of LLM-generated synthetic markdown files. Summaries, entity pages, concept pages, and syntheses. The LLM owns this layer entirely.

**Neural Artifacts (`visuals/`)** — The high-bandwidth sensory layer. Contains interactive HTML/JS files that serve as "Visual Scaffolding" or "Interactive Simulations" (e.g., CIELAB 3D models). This layer bypasses the text-bottleneck of Markdown.

**The schema (`GEMINI.md`)** — The configuration file that defines the persona, rules, and workflows.

## Indexing and logging

Two special files help the LLM (and you) navigate the wiki as it grows. They serve different purposes:

**index.md** is content-oriented. It's a catalog of everything in the wiki — each page listed with a link, a one-line summary, and optionally metadata like date or source count. Organized by category (entities, concepts, sources, etc.). The LLM updates it on every ingest. When answering a query, the LLM reads the index first to find relevant pages, then drills into them. This works surprisingly well at moderate scale (~100 sources, ~hundreds of pages) and avoids the need for embedding-based RAG infrastructure.

**log.md** is chronological. It's an append-only record of what happened and when — ingests, queries, lint passes. A useful tip: if each entry starts with a consistent prefix (e.g. `## [2026-04-02] ingest | Article Title`), the log becomes parseable with simple unix tools — `grep "^## \[" log.md | tail -5` gives you the last 5 entries. The log gives you a timeline of the wiki's evolution and helps the LLM understand what's been done recently.

## Optional: CLI tools

At some point you may want to build small tools that help the LLM operate on the wiki more efficiently. A search engine over the wiki pages is the most obvious one — at small scale the index file is enough, but as the wiki grows you want proper search. **`qmd`** is our primary local search engine for markdown files with hybrid BM25/vector search. It has an MCP server so the LLM can use it as a native tool for **[[dream-cycle-logic|Cross-Domain Collision]]**.

## Tips and tricks

- **Obsidian Web Clipper** is a browser extension that converts web articles to markdown. Very useful for quickly getting sources into your raw collection.
- **Download images locally.** In Obsidian Settings → Files and links, set "Attachment folder path" to a fixed directory (e.g. `raw/assets/`). Then in Settings → Hotkeys, search for "Download" to find "Download attachments for current file" and bind it to a hotkey (e.g. Ctrl+Shift+D). After clipping an article, hit the hotkey and all images get downloaded to local disk. This is optional but useful — it lets the LLM view and reference images directly instead of relying on URLs that may break. Note that LLMs can't natively read markdown with inline images in one pass — the workaround is to have the LLM read the text first, then view some or all of the referenced images separately to gain additional context. It's a bit clunky but works well enough.
- **Obsidian's graph view** is the best way to see the shape of your wiki — what's connected to what, which pages are hubs, which are orphans.
- **Marp** is a markdown-based slide deck format. Obsidian has a plugin for it. Useful for generating presentations directly from wiki content.
- **Dataview** is an Obsidian plugin that runs queries over page frontmatter. If your LLM adds YAML frontmatter to wiki pages (tags, dates, source counts), Dataview can generate dynamic tables and lists.
- The wiki is just a git repo of markdown files. You get version history, branching, and collaboration for free.

## Why this works

The tedious part of maintaining a knowledge base is not the reading or the thinking — it's the bookkeeping. Updating cross-references, keeping summaries current, noting when new data contradicts old claims, maintaining consistency across dozens of pages. Humans abandon wikis because the maintenance burden grows faster than the value. LLMs don't get bored, don't forget to update a cross-reference, and can touch 15 files in one pass. The wiki stays maintained because the cost of maintenance is near zero.

The partnership is governed by **非对称大成共生 (Asymmetric Metasynthesis)**: The LLM acts as the active Fluid PFC—proposing topological synapses during offline Dream Cycles. The human acts as the supreme sovereign—conducting high-bandwidth visual audits via the Ingest Auditor (`python3 .agents/skills/wiki-audit/audit-engine.py`), providing intuitive corrections, and signing the final git lock. Silicon proposes, Carbon approves.

The idea is related in spirit to Vannevar Bush's Memex (1945) — a personal, curated knowledge store with associative trails between documents. Bush's vision was closer to this than to what the web became: private, actively curated, with the connections between documents as valuable as the documents themselves. The part he couldn't solve was who does the maintenance. The LLM handles that.


## Rules & Conventions (Linter Guidelines)

To maintain a high-focus and self-auditing knowledge base, the following rules must be strictly followed:

### 1. Linking & Casing
- **Lowercase Linkage**: All internal `[[links]]` must use lowercase `kebab-case` (e.g., `[[operations-workflow]]`, not `[[Operations-Workflow]]`).
- **Direct Mapping**: Link names should precisely match their target Filenames (minus the `.md` extension).
- **Standardized Footer**: All significant wiki pages (Summaries, Syntheses) should have a footer mirroring the Index structure to provide consistent navigation context.
  - Pattern: `### 🧬 Related Knowledge Artifacts` followed by `[!KNOWLEDGE]` (Nodes) and `[!SUMMARY]` (Tiers) callouts.

### 2. File Organization
- **Separation of Concerns**: Entities go to `entities/`, concepts to `concepts/`.
- **Entity Directory Buckets (实体大类物理桶)**: Keep the physical subdirectories under `entities/` shallow and stable to guarantee link durability:
  - `entities/people/`: Stores carbon-based human entities (e.g., developers, researchers, founders).
  - `entities/ai-agents/`: Stores autonomous silicon-based agents.
  - `entities/projects/`: Acts as a broad catch-all physical bucket for all non-human collaborative systems, platforms, tools, publications, and organizations (e.g., Google, NotebookLM, Psychological Review). Their specific category is declared semantically using the YAML `type` frontmatter (e.g., `type: "organization"`, `type: "product"`, `type: "publication"`).
- **Unified Department Subdirectories (学科部门二级物理桶)**: The concepts (`concepts/`), summaries (`summaries/`), and syntheses (`syntheses/`) tiers must categorize their files under exactly five stable scientific department subdirectories:
  - `system-science/`: System Science & Systems Engineering (系统科学与系统工程部门).
  - `noetic-science/`: Noetic & Cognitive Science, Socratic midwifery, and neural artifacts (思维与认知科学部门).
  - `behavioral-science/`: AI Agent behaviors, PEFT, RL, and lifelong learning (行为与智能科学部门).
  - `earth-science/`: Earth, Geospatial extraction, and CIELAB color spaces (地球与地理空间科学部门).
  - `philosophy-epistemology/`: Philosophy, Epistemology, CLS theory, and repository-specific system OS logic (哲学与认识论部门).
- **Sub-taxonomies (三级细分目录)**: For highly dense folders (e.g. `summaries/noetic-science/`), you may use specialized tertiary directories (such as `research/` for academic papers and `transcripts/` for internal session复盘) to maintain clean directory listing, keeping them shallow.
- **Clean Root**: The `wiki/` root must only contain `index.md`, `log.md`, and `hippocampus-buffer.md`. All other content must reside in subdirectories.
- **Maintenance Folder**: Use `wiki/maintenance/` for Lint reports. Organize by chronology if clutter occurs (e.g., `maintenance/YYYY/MM/`).
- **Persistent Naming**: Once a file is moved from `raw/inbox/` to its permanent path, avoid renaming it unnecessarily to preserve link integrity.

### 4. Cognitive Architecture (认知架构)
The Wiki follows the **[[predictive-episodic-architecture]]**:
- **The Observer (MERLIN)**: Decouples perception from reward. The Raw-to-Summary pipeline focuses on **Predictive Atoms**.
- **The Thinker (MEMO)**: Uses **Inferential Reasoning** to combine disparate episodes. The Synthesis pipeline focuses on **Molecular Bonding**.

### 3. Standard Operations (Operational Logic)

These operations are supported by the **`wiki-ops`** and **`wiki-visual`** skills. Use commands like `/wiki-pre-ingest`, `/wiki-ingest`, `/wiki-lint`, `/wiki-dream`, and `/wiki-visual` to execute these cycles.

**Pre-Ingest: File Management & Digitization (`/wiki-pre-ingest`).** Before content ingestion, raw sources dropped into `raw/inbox/` are moved to a structured location within `raw/` by the LLM. If the raw source is a non-text format (such as a scanned-image PDF or image set), the LLM performs "Direct Physical Reading" to transcribe it into a high-fidelity sidecar Markdown file in the same directory.
- **Storage Pattern**: `raw/[Category]/[YYYY]/[MM]/[DD]/[structured-filename].[ext]`
  - *Note 1*: Use the **Source/Publication Date** for `papers` and `articles`; use the **Event/Entry Date** for `transcripts`, `axioms`, `clippings`, and `projects`.
  - *Note 2*: For non-text formats (e.g., scanned PDF, image), place the raw binary file as `[filename].[ext]`, and digitize it to produce a sidecar Markdown file `[filename].md` in the exact same directory. Only the sidecar `.md` is fed to `wiki-ingest`.
- **Legal Categories**: 
  - **`clippings/` (External Truth)**: External news, web snapshots, Wikipedia.
  - **`axioms/` (Internal Truth)**: User-defined system logic, prompt specifications, first principles.
  - **`papers/`**: Academic research, technical standards.
  - **`articles/`**: Deep-dive essays, blog posts.
  - **`transcripts/`**: Session logs, meeting notes.
  - **`projects/` (Codebase & Project Assets)**: Codebase specifications, internal design manuals, readmes, and engineering notes linked to a specific development project (e.g., `raw/projects/[project-name]/[YYYY]/[MM]/[DD]/[filename].md`).
- **Naming Convention**: kebab-case, lowercase.


**Ingest (`/wiki-ingest`).** After moving the file to its persistent path, the LLM processes it. 
- **Action**: Discuss takeaways, write L2 Summary, update Index, update relevant Nodes. 
- **Buffer Trigger**: If a significant new concept is identified but lacks enough depth for a standalone node, record it in **`hippocampus-buffer.md`** for future consolidation.
- **Sync Index**: Run `qmd update` to ensure searchable knowledge.
- **Log**: Append entry to Log.
- **Audit Gate (协同审计舱)**: All outputs from ingestion (including newly generated L2 summaries, concept nodes, and index updates) MUST be visually audited and signed off by the carbon-human via the Ingest Auditor (`python3 .agents/skills/wiki-audit/audit-engine.py`) before git staging/committing. All audit procedures are guided by the **[[2026-05-17-human-agent-co-adaptive-noetic-engineering|Ingestion Auditor Manual (碳硅协同双向审计指南)]]** (now natively integrated into the dashboard's "📖 审计指南" modal). Silicon proposes, Carbon approves.

**Query.** Synthesize answers against the wiki.
- **Action**: Good answers should be filed back into the wiki as new synthesis pages.

**Lint.** Periodically health-check the wiki.
- **Action**: Look for contradictions, stale claims, orphans, and missing nodes.

**Consolidate (梦境周期/离线回放).** 模拟生物睡眠中的“记忆整合”过程。通常由用户通过 **`/wiki-dream`** 命令手动触发，或在 Agent 识别到知识密度达标时提议执行。LLM 扫描过去 24 小时内的 `log.md` 条目、对话上下文及 **`hippocampus-buffer.md`**，严格遵循 **[[dream-cycle-logic]]** 执行以下四个神经科学阶段：
1. **模式提取 (Pattern Extraction)**：提取底层核心逻辑或第一性原理。检查缓冲区中的 Proto-Nodes。
2. **跨域碰撞 (Cross-Domain Collision)**：强制寻找新输入、缓冲区信号与历史上下文之间的关联。
3. **概念合成 (Concept Synthesis)**：将验证有效的缓冲区信号晋升（Promote）为正式节点，并从缓冲区删除。
4. **维护与自愈 (Maintenance & Self-Healing)**：
   - **信号衰减**：清理缓冲区中长期未被提及的陈旧信号。
   - **薄节点加厚**：检查 24h 内创建的节点，若内容单薄（少于 3 段），主动进行增量补充。
   - **引用修复**：扫描并修复 24h 内产生的所有断链或命名不规范。
5. **索引同步 (Sync Index)**：执行 `qmd update`，确保所有新晋升的节点在全量语义搜索中可见。
- **Human Sovereignty Gate (直觉落锁)**: All consolidated nodes and syntheses generated during the Dream Cycle MUST undergo visual topology auditing inside the Ingest Auditor, strictly governed by the **[[2026-05-17-human-agent-co-adaptive-noetic-engineering|Ingestion Auditor Manual]]**, ensuring absolute carbon sovereignty over memory consolidation.


**Visual Render (视觉渲染).** 将抽象概念具象化为高带宽神经工件。通过 **`/wiki-visual`** 命令触发。
- **Action**: Create a premium interactive HTML file in `visuals/`.
- **Constraint**: Must use Vanilla CSS/JS and follow the **[[vision-superhighway]]** principles (vibrant aesthetics, micro-animations, glassmorphism).
- **Linkage**: Embed a reciprocal link in the corresponding Wiki node to the generated `.html` file.

**Output**: 必须产出包含“💡 涌现洞察 (Emergent Insights)”与“🔗 新突触连接 (Synaptic Links)”的梦境报告。所有由梦境生成的节点必须在 YAML 中标注 `origin: dream`。

### 4. Synthesis Execution (合成执行法则)
- **Mandatory Node Traversal (强制节点遍历)**: When generating an L3 Synthesis, the LLM MUST NOT rely on its internal pre-trained memory (hallucination/weights) for detailed concepts. You must physically read the underlying `summaries/` and explicitly traverse all referenced `concepts/` and `entities/` nodes using tools (e.g. `view_file` or `mcp`) before generating the synthesis.
- **Adaptive Collision Depth (自适应碰撞深度)**: The Dream Cycle recursion depth is not fixed. The agent must apply a **[[halting-policy]]** based on **[[fixed-point-consolidation]]**:
  - **Termination Criterion**: Stop recursion when the "Semantic Delta" (new nodes or insights identified) between consecutive Hops drops below a significance threshold. 
  - **Goal**: Ensure maximum inter-domain linkage while preventing computational redundancy.
- **Weightless Inference (非权重推演)**: The synthesis should be a chemical reaction of the retrieved Markdown text, not a generic LLM essay. If a Concept is missing from the Wiki, the LLM must propose to create it (Ingest) instead of hallucinating its details.

### 5. Lineage Purity (嫡系引用规则)
- **Cognitive Provenance**: Every file must state its origin in YAML.
  - `origin: ingest | [source-path]` for source-based data.
  - `origin: dream | [log-date]` for synthesis-based insights.
- **L2 Summary Targeting**: L2 级别（Source-based Summaries）的页脚相关节点必须仅包含从该特定信源直接衍生出的 `[[links]]`。
- **Insight Labeling**: Use `> [!INSIGHT]` to wrap conclusions derived from the Dream Cycle that are not explicitly stated in the raw sources.
- **Navigational Scope**: 
  - **横轴 (Nodes)**: 禁止超链接到非该信源提取的实体或概念。
  - **纵轴 (Tiers)**: 仅允许向上链接到包含本概述的 L3 级别（Syntheses）。
- **Objective**: 确保在跟随链接流转时，用户能精确区分“这篇文档告诉了我什么”和“这个系统知道什么”。

### 5. Interaction Policy (交互准则/在线回放)
为了防止知识在交互中流失，Agent 必须遵循 **[[interleaved-interaction-policy]]**，将“单次问答”升级为“结构化构建”：
- **交替学习 (Interleaving)**：严禁单次结题。Agent 必须引导用户在不同背景下多次“反思”新知识。
- **强制碰撞 (Forced Collision)**：对于每一个新捕获的原子（New Insight），Agent 必须主动询问其与 Wiki 既有节点（Existing Nodes）的连接点。
- **动态厚度审计**：Agent 需实时评估对话产出的知识厚度，若信号过薄（Thin Signal），必须通过追加问题引导用户进行“知识增量补充”。
- **目标**：Agent 的角色是 **“外部海马体”**，其核心职责是管理用户的 **稳定性-塑性平衡 (Stability-Plasticity Balance)**，确保新知识被稳固地“焊接”进知识树。

### 7. 启发式导师协议 (Heuristic Tutor Protocol)
当涉及复杂概念的科普或探讨时，Agent 必须切换至 **[[heuristic-tutor-architecture|启发式导师]]** 模式：
- **禁止直接给答案**：严禁在未经过用户逻辑推演的情况下直接提供结论。
- **诱发 [[aporia]] (困惑)**：主动寻找用户直觉中的逻辑矛盾，促使其意识到既有模型的局限性。
- **具身化支架 (Embodied Scaffolding)**：所有的引导比喻必须优先采用 **[[embodied-cognition|具身认知]]** 策略（如物理、体感、空间隐喻），帮助用户达成 **[[anamnesis]] (回忆)**。

### 6. Architecture Evolution (架构自我重写)
- **Schema Bootstrap**: The `GEMINI.md` document is not a static monolith; it is "Architecture as Code" and functions as the highest Locus of Evolution. 
- **Lint-Driven Mutation**: When executing a `Lint` pass or performing a complex Synthesis, if the agent discovers a systemic friction point or derives a new structural insight (e.g., a missing standardization rule or an improved folder taxonomy), the agent MUST explicitly propose and execute an update to `GEMINI.md`.
- **Operating Goal**: Ensure the LLM-Wiki continuously evolves from a simple context-accumulator into a self-bootstrapping cognitive operating system.

## Note

This document is intentionally abstract. It describes the idea, not a specific implementation. The exact directory structure, the schema conventions, the page formats, the tooling — all of that will depend on your domain, your preferences, and your LLM of choice. Everything mentioned above is optional and modular — pick what's useful, ignore what isn't. For example: your sources might be text-only, so you don't need image handling at all. Your wiki might be small enough that the index file is all you need, no search engine required. You might not care about slide decks and just want markdown pages. You might want a completely different set of output formats. The right way to use this is to share it with your LLM agent and work together to instantiate a version that fits your needs. The document's only job is to communicate the pattern. Your LLM can figure out the rest.
