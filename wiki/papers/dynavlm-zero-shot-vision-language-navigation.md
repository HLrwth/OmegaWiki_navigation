---
title: "DyNaVLM: Zero-Shot Vision-Language Navigation System with Dynamic Viewpoints and Self-Refining Graph"
slug: dynavlm-zero-shot-vision-language-navigation
arxiv: "2506.15096"
venue: ICRA
year: 2025
tags: [VLM, navigation, scene-graph, zero-shot, graph-memory, embodied-ai, multi-robot, RAG]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "d7f69aabc6d579935cf67f5ab27edf971d9daff6"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 7
keywords: [DyNaVLM, dynamic action space, self-refining graph, collaborative graph memory, RAG, GOAT, ObjectNav]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

VLM-based navigation is constrained by fixed angular/distance action spaces that limit flexibility, and by isolated (non-shared) memory that cannot benefit from multi-robot experience. Existing methods either require task-specific training or lack persistent spatial reasoning memory.

## Key idea

DyNaVLM: end-to-end zero-shot navigation using VLMs with three key innovations: (1) **dynamic action space** — VLM selects navigation targets via visual-language reasoning rather than fixed motion primitives; (2) **self-refining graph memory** — stores object locations as topological relations, enables cross-robot memory sharing via distributed updates, and enhances decisions via RAG-style retrieval; (3) **training-free deployment** on real robots.

## Method

1. **Dynamic Action Space**: VLM reasons about target locations from visual observations without fixed angular bins.
2. **Self-Refining Graph Memory**: Graph encoding object-location relationships, continuously refined as new observations arrive; inconsistencies trigger self-correction.
3. **Cross-Robot Memory Sharing**: Distributed graph updates allow multiple robots to contribute to and benefit from a shared spatial knowledge base.
4. **RAG-Enhanced Decision Making**: Retrieved graph context augments VLM prompts for better navigation decisions.

## Results

- High performance on GOAT and ObjectNav benchmarks
- Real-world validation shows robustness and generalization
- Training-free deployment eliminates task-specific training requirement

## Limitations

- Distributed graph memory requires communication infrastructure for multi-robot settings
- Self-refining mechanism adds computational overhead
- No explicit ablation showing individual contribution of each innovation component

## Open questions

- How does cross-robot memory sharing scale with fleet size?
- Can the self-refining graph handle highly dynamic environments (moving objects)?

## My take

DyNaVLM combines several strong ideas: dynamic action spaces, self-refining graph memory, and RAG-enhanced decisions. The cross-robot memory sharing is an underexplored direction with practical value for large-scale deployments. Closely aligned with scene graph memory research directions.

## Related

- [[scene-graph]] — self-refining graph memory is the core knowledge structure
- [[scene-graph-memory]] — primary research topic
- [[modeling-dynamic-environments-scene-graph]] — related work on dynamic scene graph memory
