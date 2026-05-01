---
title: "Using LLM outputs as navigation heuristics outperforms using LLM outputs as direct plans"
slug: "llm-semantic-heuristics-outperform-direct-llm-plans-for-navigation"
tags: [LLM, navigation, heuristic, planning, semantic-knowledge]
confidence: 0.78
status: supported
source_papers:
  - navigation-large-language-models-semantic-guesswork
date_added: 2026-05-01
---

## Statement

Incorporating LLM outputs as a heuristic to bias a dedicated planner (Language Frontier Guide) outperforms both uninformed exploration and direct LLM-plan-following approaches on object navigation tasks, because the planner can override incorrect LLM suggestions while still benefiting from correct ones.

## Evidence

- `{source: navigation-large-language-models-semantic-guesswork, type: supports}` — LFG outperforms uninformed frontier exploration and direct LLM navigation on Habitat ObjectNav and real-world environments.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Is the heuristic framing still beneficial when LLMs become more grounded via VLMs?
