---
title: "Grounding LLM plans with skill affordance functions enables successful long-horizon robot task execution"
slug: "llm-affordance-grounding-enables-long-horizon-planning"
tags: [LLM, affordance, robot-planning, long-horizon, grounding]
confidence: 0.90
status: supported
source_papers:
  - say-grounding-language-robotic-affordances
date_added: 2026-05-01
---

## Statement

Multiplying LLM-scored action probabilities with learned skill affordance value functions enables robots to execute long-horizon, abstract natural language instructions with ~2× the success rate of non-grounded LLM baselines.

## Evidence

- `{source: say-grounding-language-robotic-affordances, type: supports}` — SayCan achieves ~85% success on 101 real-world kitchen tasks; affordance grounding nearly doubles performance vs. LLM-only baseline.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does this generalize to skill libraries with hundreds rather than dozens of skills?
- How sensitive is the result to the quality of the value function estimates?
