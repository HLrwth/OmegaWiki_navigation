---
title: "NavGPT: Explicit Reasoning in Vision-and-Language Navigation with Large Language Models"
slug: "navgpt-explicit-reasoning-vision-language-navigation"
arxiv: "2305.16986"
venue: "AAAI"
year: 2024
tags: [VLN, LLM, zero-shot, explicit-reasoning, chain-of-thought, GPT]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: "8199c9d55dd998f69f703e0ad250ca0697e3ad27"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 360
keywords: [NavGPT, VLN, LLM, zero-shot, explicit reasoning, GPT, R2R, navigation planning]
domain: Robotics
code_url: "https://github.com/GengzeZhou/NavGPT"
cited_by: []
---

## Problem

LLM-based VLN agents have not been systematically evaluated on their ability to perform explicit, interpretable reasoning for navigation — including sub-goal decomposition, landmark identification, progress tracking, and plan adjustment.

## Key idea

NavGPT: a purely LLM-based (GPT-4/ChatGPT) VLN agent that performs zero-shot sequential action prediction with explicit chain-of-thought reasoning. At each step, NavGPT receives textual descriptions of visual observations, navigation history, and explorable directions; it reasons about current status and decides the next action.

## Method

Text-based interface: visual observations converted to text descriptions by image captioning + object detection. NavGPT prompts the LLM with observation, history, and candidate directions formatted as natural language. LLM outputs step-by-step reasoning chain and next action. Additional demonstrations: LLM-generated navigation instructions and top-down trajectory drawing from navigation history.

## Results

NavGPT demonstrates high-level planning capabilities: sub-goal decomposition, landmark identification, commonsense integration, progress tracking, plan adjustment. Zero-shot R2R performance still below trained models, but interpretability advantage is clear. High-quality navigation instruction generation from observations.

## Limitations

Zero-shot performance below supervised SOTA on R2R. Text description of visual observations loses detail vs. direct visual input. Multiple VLM calls per step adds latency and API cost.

## Open questions

- How does NavGPT scale with multi-modal LLM input (direct image tokens)?
- Can the explicit reasoning be distilled into a smaller model?

## My take

A landmark paper establishing explicit LLM reasoning as a new paradigm for VLN interpretation. The reasoning chain is a significant interpretability advance over black-box learned models. NavGPT-2 directly addresses the visual input limitation identified here.

## Related

- [[vision-language-navigation]]
- [[llm-skill-affordance-grounding]]
- [[topological-map]]

## Claims

- supports: [[explicit-llm-reasoning-enables-interpretable-vln]]
