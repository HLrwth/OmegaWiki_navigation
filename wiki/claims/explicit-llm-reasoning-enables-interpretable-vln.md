---
title: "Explicit LLM chain-of-thought reasoning enables interpretable VLN with high-level planning capabilities"
slug: "explicit-llm-reasoning-enables-interpretable-vln"
tags: [VLN, LLM, chain-of-thought, interpretability, zero-shot, reasoning]
confidence: 0.85
status: supported
source_papers:
  - navgpt-explicit-reasoning-vision-language-navigation
date_added: 2026-05-01
---

## Statement

A purely LLM-based VLN agent (NavGPT) can perform explicit, interpretable high-level navigation planning — sub-goal decomposition, landmark identification, progress tracking, plan adjustment — in a zero-shot manner, while generating high-quality navigation instructions as a byproduct.

## Evidence

- `{source: navgpt-explicit-reasoning-vision-language-navigation, type: supports}` — NavGPT demonstrates all listed reasoning capabilities on R2R zero-shot tasks, with high-quality instruction generation and trajectory drawing.

## Counter-evidence

Zero-shot absolute performance falls below trained supervised models on R2R SR.

## Linked ideas

## Open questions

- Does explicit reasoning remain interpretable as instruction complexity increases?
