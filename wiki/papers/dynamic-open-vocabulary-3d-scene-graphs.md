---
title: "Dynamic Open-Vocabulary 3D Scene Graphs for Long-Term Language-Guided Mobile Manipulation"
slug: "dynamic-open-vocabulary-3d-scene-graphs"
arxiv: ""
venue: "IEEE RA-L"
year: 2025
tags: [scene-graph, dynamic-environment, open-vocabulary, mobile-manipulation, long-term-tasks, VLM]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "915bea15d4ea75b234792b54bfb290928fe64677"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 37
keywords: [DovSG, dynamic scene graph, open-vocabulary, mobile manipulation, local update, RGB-D]
domain: Robotics
code_url: "https://bjhyzj.github.io/dovsg-web"
cited_by: []
---

## Problem

Traditional 3D scene graph methods assume static environments; in real-world manipulation tasks, environments change frequently due to human-robot interactions and the robot's own actions. Full scene reconstruction after each change is too expensive for long-term task execution.

## Key idea

DovSG: a dynamic open-vocabulary 3D scene graph framework for mobile manipulation. Introduces a local update mechanism that modifies only the affected graph subregion after an interaction, avoiding full reconstruction. Open-vocabulary object detection via VLMs provides language-aligned semantic features. A language-guided task planner interfaces with the graph for long-term task execution.

## Method

Pipeline: (1) RGB-D input → VLM-based open-vocabulary instance segmentation; (2) 3D scene graph construction with spatial relationship edges; (3) local update mechanism — after robot action or human modification, only the affected region's nodes and edges are re-computed; (4) language-guided task planner uses the graph for action sequencing. Validated in real-world environments with varying degrees of scene modification.

## Results

Demonstrates effective long-term task execution in dynamically changing real environments. Superior performance vs. static scene graph methods on tasks requiring adaptation to scene changes.

## Limitations

Local update assumes changes are spatially local — large-scale rearrangements may require more extensive re-computation. Does not address temporal consistency across long multi-day deployments.

## Open questions

- How does DovSG handle simultaneous multiple changes (e.g., multi-human environments)?
- What is the computational overhead of the local update vs. full reconstruction?

## My take

A practical contribution: the local update mechanism addresses a real deployment challenge for scene graphs in manipulation. Open-vocabulary grounding via VLMs is now standard; the novelty is the efficient dynamic update scheme.

## Related

- [[scene-graph]]
- [[open-vocabulary-perception]]

## Claims

- supports: [[local-update-scene-graphs-enable-dynamic-environment-tasks]]
