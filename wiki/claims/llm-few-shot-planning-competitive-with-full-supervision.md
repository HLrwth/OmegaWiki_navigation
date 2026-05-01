---
title: "Few-shot LLM planning with physical grounding achieves competitive task success with <1% training data"
slug: "llm-few-shot-planning-competitive-with-full-supervision"
tags: [LLM, few-shot, embodied-AI, planning, ALFRED, data-efficiency]
confidence: 0.78
status: supported
source_papers:
  - llm-planner-few-shot-grounded-planning
date_added: 2026-05-01
---

## Statement

An LLM-based planner with physical grounding (environment feedback for replanning) achieves competitive success rates on ALFRED embodied tasks using fewer than 0.5% of training examples, while standard supervised methods fail almost entirely under the same few-shot regime.

## Evidence

- `{source: llm-planner-few-shot-grounded-planning, type: supports}` — LLM-Planner with <0.5% training data approaches full-data supervised baseline performance on ALFRED; standard few-shot supervised methods score near zero.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does this data efficiency advantage hold in real-robot settings?
- Is the advantage specific to ALFRED's task structure or general?
