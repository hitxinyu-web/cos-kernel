---
title: "Asymmetric Rollback Ledger — Skill & Schema Impact Log"
type: "maintenance"
origin: "lint | .agents/skills/wiki-lint/scripts/lint.py"
---

# 📒 Skill & Schema Impact Ledger (Negative Knowledge Ledger)

> Per `GEMINI.md` §7: When a skill, script, or schema rule is rolled back or rejected, revert the executable rule while permanently recording the failed hypothesis and root cause here so future sessions never repeat the same trap.

| Date | Target | Hypothesis | Outcome | Root Cause & Lesson |
| :--- | :--- | :--- | :--- | :--- |
| 2026-12-05 | Public Export Pipeline | Dual-mode link projection (`[[slug]]` internal → RFC 3986 `.md` external) | **Kept** | Preserves low-friction LLM authoring in private source while enabling zero-lock-in GitHub & GitHub Pages navigation |
