---
title: "LLM-A*: Large Language Model Enhanced Incremental Heuristic Search on Path Planning"
slug: "llm-large-language-model-enhanced-incremental"
arxiv: "2312.11556"
venue: "ACL Findings"
year: 2024
tags: [path-planning, LLM, heuristic-search, A-star, hybrid-planning]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "22879541488b8e27c8a2fc7110e468cd698f2249"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 62
keywords: [LLM, A*, path planning, heuristic search, hybrid, route planning]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Traditional A* ensures path validity but suffers from computational and memory inefficiency in large state spaces. LLMs excel at broad environmental reasoning but fail at detailed spatial/temporal reasoning, leading to invalid or inefficient routes.

## Key idea

LLM-A*: synergistically combine A*'s precise pathfinding with LLMs' global reasoning. LLM provides high-level guidance and global environmental context; A* handles fine-grained path validity and local optimization. Hybrid approach addresses computational/memory limitations of A* while maintaining path validity.

## Method

LLM provides global context about the environment (room connectivity, likely shortcuts, semantic layout). A* uses LLM-generated hints as heuristic guidance for state prioritization. Incremental approach allows LLM to refine guidance as the search progresses. Integrated to enhance time and space complexity in large-scale scenarios.

## Results

Improved pathfinding efficiency (time and space) while maintaining path validity. Particularly effective in large-scale scenarios where pure A* is computationally prohibitive.

## Limitations

LLM inference overhead at each planning step. Correctness of LLM heuristics not guaranteed; fallback to pure A* needed when LLM suggests invalid paths.

## Open questions

- How does LLM-A* scale to 3D environments with continuous action spaces?
- Can the LLM be finetuned specifically for heuristic generation?

## My take

An interesting hybrid — using LLMs for what they do well (global semantic reasoning) and A* for what it does well (guaranteed-valid local search). The integration is principled, though the practical speedup depends heavily on LLM response quality and speed.

## Related

- [[scene-graph-memory]]
- [[vision-language-navigation]]
