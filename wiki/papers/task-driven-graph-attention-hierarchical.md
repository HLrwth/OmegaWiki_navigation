---
title: "Task-Driven Graph Attention for Hierarchical Relational Object Navigation"
slug: task-driven-graph-attention-hierarchical
arxiv: ""
venue: "IROS"
year: 2023
tags: [scene-graph, GNN, object-navigation, hierarchical, graph-attention, embodied-ai, navigation]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: [HRON, hierarchical relational object navigation, scene graph, GNN, task-driven attention, object-furniture-room hierarchy]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Hierarchical relational object navigation (HRON) — finding objects specified by logical predicates in a hierarchy (object → furniture → room, e.g., "apple on table in kitchen") — requires efficient reasoning about object relations. Conventional representations (images, 2D maps) are insufficient; a structured representation that can capture relational context is needed.

## Key idea

Scene graphs are the best-suited representation for HRON. A GNN backbone with **task-driven attention** extracts task-relevant features from scene graphs for object navigation, enabling better scalability and learning efficiency in large environments with long-horizon, partially observable navigation.

## Method

1. **Scene Graph Input**: Object-furniture-room hierarchy encoded as scene graph.
2. **GNN Backbone**: Graph neural network processes scene graph structure.
3. **Task-Driven Attention**: Attention mechanism conditioned on current task goal (predicate structure) to focus on relevant nodes.
4. **Navigation Policy**: Uses task-driven scene graph features for action selection.

## Results

- Scene graphs outperform images and 2D maps for HRON task
- Task-driven attention improves scalability and learning efficiency vs. baselines
- Experimental validation on simulated large home environments

## Limitations

- Requires accurate scene graph construction during navigation
- HRON task setting with hierarchical predicates may be rare in practice
- Simulation only

## Open questions

- Can task-driven attention scale to open-vocabulary predicates?
- How does the approach handle ambiguous predicate matches?

## My take

Solid demonstration of scene graphs' advantage over other representations for hierarchical relational navigation. The task-driven attention is a practical design that focuses graph reasoning on task-relevant substructures. The HRON task formulation is well-motivated.

## Related

- [[scene-graph]] — core representation for hierarchical object navigation
- [[object-goal-navigation]] — related navigation task
