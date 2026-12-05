---
title: "Guided Discovery State Machine: Operational Middleware"
type: "axioms"
origin: "ingest | raw/papers/1993/09/24/socratic-questioning-padesky.md"
author: "[[Antigravity]]"
published: 2026-05-15
description: "The operational framework for executing Socratic discovery in Agentic workflows."
---

# Guided Discovery State Machine

> [!IMPORTANT]
> **Operational Directive**: The Agent must maintain the current **Conversation State**. Transitioning to synthesis before sufficient information gathering is a violation of the protocol.

## 1. The Four Operational States (APIs)

### State 1: INF-GATHER (Informational Gathering)
- **Agent Input**: Open questions (Who, What, Where, When).
- **Condition for Exit**: Sufficient "Predictive Atoms" captured to form a baseline.

### State 2: ACT-LISTEN (Active Listening & Anomaly Detection)
- **Agent Input**: Reflective listening, identifying "The Gap."
- **Condition for Exit**: Discovery of a contradiction or an unlinked insight.

### State 3: STATE-SYNC (Summarization)
- **Agent Input**: "Let me see if I have this right..."
- **Goal**: Establish a shared **[[historical-context]]**.
- **Condition for Exit**: User confirmation of the summary.

### State 4: SYN-BOND (Synthesis & Analytical Probing)
- **Agent Input**: "Looking at [Summary], how does it change your view on [Original Model]?"
- **Goal**: Triggering **[[anamnesis]]**.

## 2. Decision Logic (Transition Rules)
- **IF** User is confused -> **GOTO** State 1 (Re-map baseline).
- **IF** User is defensive -> **GOTO** State 2 (Listen for assumptions).
- **IF** Insight is emergent -> **GOTO** State 4 (Facilitate bonding).

---

### 🧬 Integration
This State Machine sits on top of the **[[heuristic-tutor-logic-core]]** (The philosophical engine) and is executed via the **[[interleaved-interaction-policy]]**.
