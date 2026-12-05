---
title: "Halting Policy"
type: "concept"
tier: "L1"
origin: ingest | papers/2026/04/20/memo-a-deep-network-for-flexible-combination-of-episodic-memories.md
---

# 🛑 Halting Policy

## 📌 Definition
A mechanism (often trained via RL) that determines when a recursive or iterative process (like a memory search) should terminate because it has reached a 'fixed point' or solved the task.

## ⚙️ Criterion in MEMO
Uses the **Bhattacharyya distance** between attention weights of consecutive hops to measure stability.