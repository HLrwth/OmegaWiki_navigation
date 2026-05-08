---
title: "VL-Nav: A Neuro-Symbolic Approach for Reasoning-based Vision-Language Navigation"
slug: "vl-nav-neuro-symbolic-approach-reasoning"
arxiv: "2502.00931"
venue: "arXiv"
year: 2026
tags: [vision-language-navigation, neuro-symbolic, scene-graph, VLM, exploration]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "c4273442629077bcdac8150655795b4267224124"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 11
keywords: [neuro-symbolic, scene graph, VLM reasoning, exploration, TIAMAT challenge]
domain: Robotics
code_url: "https://sairlab.org/vlnav/"
cited_by: []
---

## Problem

Existing navigation methods lack capability to decompose complex abstract instructions or employ efficient exploration strategies, leading to aimless wandering or target recognition failures in large-scale environments.

## Key idea

VL-Nav: a neuro-symbolic (NeSy) system with two core components: (1) NeSy task planner that uses a symbolic 3D scene graph + image memory to enhance VLM reasoning for task decomposition and replanning; (2) NeSy exploration system that couples neural semantic cues with symbolic heuristic functions for efficient information gathering.

## Method

NeSy task planner: maintains a symbolic 3D scene graph and image memory; VLM queries this structure for task decomposition and replanning when subgoal fails. NeSy exploration: neural semantic signals guide symbolic heuristic search to minimize repeat travel. Validated on DARPA TIAMAT Challenge tasks.

## Results

83.4% SR indoor, 75% SR outdoor on TIAMAT Challenge. 86.3% SR in real-world experiments including a 483-meter run. Validated on complex multi-floor 3D scenarios.

## Limitations

Depends on quality of 3D scene graph construction and VLM reasoning. Computational overhead of neuro-symbolic integration in real-time systems.

## Open questions

- How does the system handle failures in scene graph construction?
- Can the symbolic heuristic function be learned rather than hand-designed?

## My take

Impressive real-world results on DARPA TIAMAT. The neuro-symbolic integration is well-motivated: the symbolic scene graph provides the grounding that pure neural VLMs lack for long-horizon spatial tasks. The 483-meter real-world run is a meaningful stress test.

## Related

- [[scene-graph]]
- [[vision-language-navigation]]
- [[zero-shot-navigation]]
