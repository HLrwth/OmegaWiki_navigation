---
title: "MapGPT: Map-Guided Prompting with Adaptive Path Planning for Vision-and-Language Navigation"
slug: "chen-et-al-2024-mapgpt"
arxiv: "2401.07314"
venue: "ACL"
year: 2024
tags: [vln, vision-language-navigation, llm, zero-shot, map-guided, gpt4]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: ["MapGPT", "VLN", "GPT-4", "online linguistic map", "adaptive path planning", "zero-shot", "topological map"]
domain: NLP
code_url: "https://chen-judge.github.io/MapGPT/"
cited_by: []
---

## Problem

Zero-shot VLN agents prompt GPT-4 to select among local candidate locations without constructing a global map, limiting exploration efficiency and global spatial reasoning.

## Key idea

MapGPT builds an online linguistic-form map encoding node information and topological relationships, prompting GPT-4 with this global map to enable global exploration and adaptive multi-step path planning.

## Method

At each step, MapGPT constructs an online map as structured text with nodes (visited/candidate locations) and edges (navigable connections). This map is injected into GPT-4/GPT-4V prompts. An adaptive planning mechanism selects multi-step sub-goals based on the global map, systematically exploring candidate nodes step by step.

## Results

State-of-the-art zero-shot performance on R2R (~10% SR improvement) and REVERIE (~12% SR improvement) benchmarks. Works with both GPT-4 (text) and GPT-4V (vision). Demonstrates emergent global thinking and path planning abilities.

## Limitations

Only tested in simulator with idealized assumptions. Large gap to fine-tuned models. LLM inference cost is high for real-time deployment. Map grows unbounded in large environments.

## Open questions

Can map-guided prompting scale to real-world environments with noisy sensing? How to compress the map efficiently as the environment grows?

## My take

Elegant prompting approach that surfaces the global map to the LLM, enabling genuine spatial planning. The 10-12% SR gains over prior zero-shot methods are substantial. A good baseline for zero-shot VLN research.

## Related

- [[topological-map]] (concept)
- [[vision-language-navigation]] (topic)
