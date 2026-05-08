---
title: "LLM-A*: Large Language Model Enhanced Incremental Heuristic Search on Path Planning"
slug: llm-a-star-large-language-model-path
arxiv: ""
venue: "EMNLP"
year: 2025
tags: [LLM, path-planning, A-star, heuristic-search, embodied-ai, navigation, robotics]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "8bb5b517012530244497beb4d1b7257d3c76661c"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 79
keywords: [LLM-A-star, LLM, A-star, path planning, heuristic search, time complexity, space complexity]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Traditional pathfinding algorithms (A* and variants) guarantee valid paths but suffer from computational and memory inefficiency in large state spaces. LLMs can provide global environmental understanding and commonsense reasoning but fail at precise spatial/temporal path reasoning, often producing invalid or inefficient routes.

## Key idea

LLM-A*: combine A*'s precise pathfinding with LLM's global reasoning. LLM provides high-level environmental context and informed search direction; A* ensures path validity and local optimality. The hybrid reduces time and space complexity while maintaining path validity in large-scale navigation scenarios.

## Method

1. **A* Component**: Standard A* for guaranteed valid path computation.
2. **LLM Component**: LLM analyzes global environment context to provide informed heuristics or search direction priorities.
3. **Integration**: LLM-guided A* focuses search toward promising regions based on LLM commonsense reasoning, reducing exploration of irrelevant areas.

## Results

- Improved pathfinding efficiency (time and space complexity) vs. A* alone in large-scale scenarios
- Maintains path validity (unlike pure LLM approaches)
- Demonstrated effectiveness in complex navigation environments

## Limitations

- LLM inference overhead may offset computational savings in small environments
- LLM heuristics are not guaranteed optimal; may bias search incorrectly
- Evaluation settings and comparison baselines not fully detailed in abstract

## Open questions

- Can LLM-A* be used for multi-agent path planning?
- How does it handle environments with changing obstacles?

## My take

A practical hybrid that addresses complementary weaknesses: A* is computationally expensive in large spaces; LLM alone gives invalid paths. The combination is intuitive. Most relevant to navigation in large environments (city-scale, multi-floor). Less directly relevant to scene graph memory, but connects to planning efficiency.

## Related

- [[topological-map]] — A* runs on topological graph for navigation
- [[object-goal-navigation]] — path planning is a component of object navigation
