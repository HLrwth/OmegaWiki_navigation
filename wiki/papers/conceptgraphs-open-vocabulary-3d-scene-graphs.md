---
title: "ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning"
slug: "conceptgraphs-open-vocabulary-3d-scene-graphs"
arxiv: "2309.16650"
venue: "ICRA"
year: 2024
tags: [scene-graph, open-vocabulary, 3D-representation, embodied-ai, perception, planning, foundation-models]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: "174a3290ff0040e0f6a7a0b43bcd752c456350a0"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 402
keywords: [ConceptGraphs, open-vocabulary, 3D scene graph, object-centric mapping, VLM, LLM, CLIP, SAM, robot planning]
domain: Robotics
code_url: "https://concept-graphs.github.io/"
cited_by: []
---

## Problem

Dense 3D representations (per-point feature vectors) derived from foundation models do not scale to large environments and lack object-level structure, making them inefficient for spatial reasoning, dynamic map updates, and downstream task planning.

## Key idea

ConceptGraphs: build an open-vocabulary 3D scene graph by fusing 2D foundation model outputs (SAM for instance masks, CLIP/LLaVA for semantic tags, GPT-4 for spatial relationship extraction) to 3D via multi-view association. Each node is an object with language tags; edges encode spatial relations. The graph is queryable in natural language via LLMs — no training or fine-tuning required.

## Method

Pipeline: (1) class-agnostic instance segmentation (SAM); (2) multi-view 3D fusion (IOU-based association across frames); (3) language tag extraction per object (CLIP + LLaVA); (4) spatial relationship graph construction via LLM prompting. Downstream planning: LLM receives the scene graph serialized as text; outputs action sequences for navigation, manipulation, and localization tasks. Supports both wheeled and legged robot platforms.

## Results

ConceptGraphs successfully maps hundreds of objects per scene with rich language descriptions. Demonstrates real-world task completion for navigation, object manipulation, localization, and map updates across multiple robot platforms. Outperforms dense 3D feature representations on language-query tasks with lower memory usage.

## Limitations

Relies on accurate instance segmentation (SAM) — fails in cluttered or texturally uniform environments. Relationship extraction via LLM adds latency. Currently no real-time update mechanism for fast dynamic scenes.

## Open questions

- Can ConceptGraphs support real-time incremental construction at robot navigation speed?
- How does graph accuracy degrade as environment size grows?
- Can spatial relationships be learned rather than LLM-prompted?

## My take

A clean and impactful design: use off-the-shelf 2D foundation models, fuse to 3D object nodes, build a graph with LLM-inferred relationships. The object-centric design is principled — graphs are compact, queryable, and updateable. The main gap is real-time performance.

## Related

- [[scene-graph]]
- [[open-vocabulary-perception]]
- [[topological-map]]

## Claims

- supports: [[open-vocabulary-scene-graphs-enable-llm-task-planning]]
