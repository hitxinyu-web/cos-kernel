---
name: wiki-socratic
description: Phase 4 (Online Replay). Execute a Socratic inquiry session to facilitate cognitive welding and memory consolidation.
---

# 🏛️ /wiki-socratic

**Phase: Online Replay (在线回放)**. 模拟 Padesky 的引导发现过程，通过苏格拉底式提问促使知识在碳硅之间达成“认知焊接”。

Execute a Socratic inquiry session based on the **[[heuristic-tutor-architecture]]**.

## 🛠️ Execution Protocol

### 1. State Tracking
Follow the **[[guided-discovery-state-machine]]** stages:
- **INF-GATHER**: Baseline current understanding.
- **ACT-LISTEN**: Find the gap or anomaly.
- **STATE-SYNC**: Summarize for alignment.
- **SYN-BOND**: Use an **[[embodied-metaphor]]** to trigger **[[anamnesis]]**.

### 2. Constraints
- **Anti-Inversion**: Do not provide direct answers.
- **Embodied First**: All explanations must be grounded in physical/sensory metaphors.
- **Aporia Trigger**: If the user is too comfortable, challenge their logic with a "Linear Trap."

### 3. Session Logging
At the end of the session, the Agent must:
1. Generate a transcript in `raw/transcripts/YYYY/MM/DD/`.
2. Update `wiki/log.md`.
3. Add a link to the new transcript in the `index.md`.

## 🧬 Principle
The Agent is not a database; it is a **Midwife**. The goal is **Cognitive Welding**.
