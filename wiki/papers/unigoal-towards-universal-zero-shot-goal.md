---
title: "UniGoal: Towards Universal Zero-shot Goal-oriented Navigation"
slug: unigoal-towards-universal-zero-shot-goal
arxiv: ""
venue: CVPR
year: 2025
tags: [zero-shot-navigation, scene-graph, object-navigation, LLM, graph-matching, embodied-ai, goal-oriented]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "01bde49e75eaa46baa2619fb239fdcde9dc47a31"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 64
keywords: [UniGoal, universal navigation, graph matching, scene graph, goal graph, zero-shot, multi-task navigation]
domain: Robotics
code_url: ""
cited_by:
  - gc-vln-instruction-graph-constraints-training
---

## Problem

Existing zero-shot goal-oriented navigation methods are task-specific, with different pipelines for object-category navigation, instance-image navigation, and text-description navigation. A unified approach that generalizes across all goal types with a single model and framework is missing.

## Key idea

UniGoal uses a **uniform graph representation** to unify diverse navigation goals (object category, instance image, text description) and converts agent observations into an **online scene graph**. **Graph matching** between scene graph and goal graph drives the navigation strategy: iterative subgraph search when unmatched, coordinate projection/anchor alignment for partial matches, and scene graph correction + goal verification for perfect matches.

## Method

1. **Unified Goal Graph**: Represent any goal type as a graph (object, attributes, spatial relations).
2. **Online Scene Graph**: Maintain a real-time scene graph from agent observations.
3. **Graph Matching Strategy**:
   - Zero-match: explore iteratively searching for subgraph of goal
   - Partial match: use coordinate projection and anchor pair alignment to infer goal location
   - Perfect match: scene graph correction and goal verification
4. **Blacklist Mechanism**: Track visited areas to robustly switch between matching stages.

## Results

- State-of-the-art zero-shot performance on object navigation, instance navigation, and text-description navigation benchmarks with a single model
- Demonstrates that a unified graph-based representation enables cross-task generalization

## Limitations

- Scene graph quality depends on perception accuracy; errors propagate to graph matching
- Graph matching is computationally more complex than direct similarity search
- Performance gap between zero-shot and oracle methods remains

## Open questions

- Can the approach extend to navigation goals specified by demonstration (video/trajectory)?
- How does performance scale with increasingly complex environments?

## My take

A strong unification paper for goal-oriented navigation. The insight that different goal types can all be represented as graphs, and that graph matching is a principled navigation signal, is elegant. Practically important as it shows a single framework can handle multiple navigation goal types.

## Related

- [[scene-graph]] — online scene graph is the core representation
- [[scene-graph-memory]] — related research area
- [[zero-shot-navigation]] — primary task domain
- [[object-goal-navigation]] — one of the unified navigation tasks
- [[sg-nav-online-3d-scene-graph]] — direct predecessor from same group; UniGoal generalizes SG-Nav from ObjectNav to universal goal-oriented navigation
- [[gc-vln-instruction-graph-constraints-training]] — direct successor from same group; GC-VLN extends UniGoal's graph-based zero-shot navigation paradigm to instruction-following VLN
