---
title: "How To Not Train Your Dragon: Training-free Embodied Object Goal Navigation with Semantic Frontiers"
slug: how-not-train-dragon-training-free
arxiv: ""
venue: CoRL
year: 2023
tags: [object-navigation, training-free, semantic-frontier, scene-graph, SLAM, embodied-ai, zero-shot]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "d2bf230a0229a98066b47f8635ec0b45e26b86e1"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 96
keywords: [training-free, semantic frontier, scene graph, VSLAM, spatial scene graph, object goal navigation, Gibson]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

State-of-the-art object goal navigation methods rely on expensive data-driven training (RL, imitation learning), making them costly to train, hard to debug, and limited in transferability. A modular, training-free approach combining classical and learning methods is desirable.

## Key idea

A modular training-free approach using V-SLAM for structured scene representation (2D occupancy map, semantic point cloud, spatial scene graph) combined with **semantic frontier exploration**. Language priors and scene statistics are propagated on scene graphs to inject semantic knowledge into geometric frontier selection, enabling reasoning about the most promising area to find a target object.

## Method

1. **V-SLAM Scene Representation**: Build 2D occupancy map, semantic point cloud, and spatial scene graph from RGB-D.
2. **Semantic Frontier Extraction**: Identify frontier regions (boundaries of explored/unexplored space) from the occupancy map.
3. **Semantic Propagation**: Propagate object-room language priors on scene graph to score frontiers by likelihood of containing the target.
4. **Frontier Selection**: Navigate to frontier with highest semantic score.

## Results

- Outperforms previous state-of-the-art on Gibson benchmark for object goal navigation
- Achieves this without any task-specific training
- Demonstrates explainability and transferability advantages of modular design

## Limitations

- Building reliable V-SLAM and scene graph in real environments introduces perception failures
- Language priors may not cover unusual object-room associations
- Frontier exploration can be inefficient in large complex environments

## Open questions

- Can semantic propagation be extended to handle multi-level room hierarchies?
- How to update priors based on observations (Bayesian update)?

## My take

A clean paper demonstrating that combining VSLAM + scene graph + language priors can match or exceed trained RL baselines. The training-free approach is practical for deployment. Semantic frontier exploration is an intuitive and effective idea.

## Related

- [[scene-graph]] — spatial scene graph for semantic propagation
- [[object-goal-navigation]] — primary task
