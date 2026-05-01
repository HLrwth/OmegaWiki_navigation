---
title: "Language-Grounded Dynamic Scene Graphs for Interactive Object Search with Mobile Manipulation"
slug: "language-grounded-dynamic-scene-graphs-interactive"
arxiv: "2403.08605"
venue: "RAL"
year: 2024
tags: [scene-graph, mobile-manipulation, open-vocabulary, LLM, interactive-search]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: [dynamic scene graph, mobile manipulation, language grounding, open-vocabulary, zero-shot]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Mobile manipulation robots need to autonomously execute long-horizon tasks in large unexplored environments. Existing work focuses on explored environments and handles navigation or manipulation in isolation, not jointly.

## Key idea

Ground LLMs within structured representations derived from open-vocabulary scene graphs, dynamically updated as the environment is explored. Tightly interleave these representations with an object-centric action space for zero-shot, open-vocabulary mobile manipulation.

## Method

Builds dynamic scene graphs from open-vocabulary object detections as the robot explores. LLM reasons over the scene graph structure to plan interactive object search. Object-centric action space directly ties planning to detected entities. Zero-shot and readily extendable without task-specific training.

## Results

Demonstrated in semantic interactive search task in large realistic indoor environments (simulation + real world). Substantially improved search efficiency vs. conventional and SOTA baselines.

## Limitations

Depends on quality of open-vocabulary object detection. LLM inference adds decision latency. Zero-shot generalization may degrade for highly abstract task descriptions.

## Open questions

- How does the dynamic scene graph handle rapidly changing environments (e.g., objects moved by humans)?
- What is the performance ceiling on more abstract semantic tasks?

## My take

A principled integration of dynamic scene graphs with LLM reasoning for mobile manipulation. The zero-shot, open-vocabulary nature is a significant practical advantage. The interleaving of scene graph representation with action space is a key architectural contribution.

## Related

- [[scene-graph]]
- [[zero-shot-navigation]]
- [[open-vocabulary-perception]]
