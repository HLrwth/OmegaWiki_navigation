---
title: "Navigation with Large Language Models: Semantic Guesswork as a Heuristic for Planning"
slug: "navigation-large-language-models-semantic-guesswork"
arxiv: "2310.10103"
venue: "CoRL"
year: 2023
tags: [navigation, LLM, frontier-exploration, heuristic, semantic-knowledge, planning]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "e7f2818d27829232f71628b70849826910b1fe16"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 158
keywords: [LFG, Language Frontier Guide, semantic guesswork, frontier exploration, LLM heuristic, navigation]
domain: Robotics
code_url: "https://sites.google.com/view/lfg-nav/"
cited_by: []
---

## Problem

LLMs encode rich semantic knowledge (e.g., "kitchens adjoin living rooms") but cannot be blindly trusted to plan navigation in specific environments because they are not grounded in the robot's real-world observations. Using LLM outputs directly as plans risks executing wrong actions.

## Key idea

Language Frontier Guide (LFG): use LLM as a search heuristic rather than a planner. The LLM scores frontier candidates (unvisited locations) based on semantic knowledge. These scores bias — but do not replace — a heuristic planner. The method is map-representation agnostic (works with topological or metric maps).

## Method

Frontier-based exploration: maintain set of unvisited frontier points. VLM (vision-language model) grounds frontiers in text descriptions. LLM scores each frontier for its likelihood to lead toward the goal. Planner uses LLM scores as a heuristic to prioritize exploration. Works with both geometric (metric map) and learning-based (topological map) navigation backends.

## Results

LFG outperforms uninformed frontier exploration and direct LLM planning approaches on Habitat ObjectNav benchmark and real-world navigation tasks.

## Limitations

LLM scoring adds latency per planning step. Grounding of frontier points to text via VLM may be noisy. Does not close the loop on LLM failures — if the LLM scores all frontiers poorly, the planner may perform no better than uninformed search.

## Open questions

- Can LLM heuristics be confidence-calibrated to be ignored when uncertain?
- How does performance scale with better (more grounded) VLMs for frontier description?

## My take

A principled framing: treat LLM outputs as heuristics, not plans. This avoids the failures of direct LLM planning while still benefiting from semantic priors. The key insight — LLMs should influence but not control navigation decisions — is important and underappreciated.

## Related

- [[topological-map]]
- [[llm-skill-affordance-grounding]]
- [[vision-language-navigation]]

## Claims

- supports: [[llm-semantic-heuristics-outperform-direct-llm-plans-for-navigation]]
