---
title: "How To Not Train Your Dragon: Training-free Embodied Object Goal Navigation with Semantic Frontiers"
slug: "how-train-your-dragon-training-free"
arxiv: "2305.16925"
venue: "RAL"
year: 2023
tags: [object-navigation, training-free, semantic-frontiers, scene-graph, V-SLAM]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "d2bf230a0229a98066b47f8635ec0b45e26b86e1"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 96
keywords: [object goal navigation, training-free, semantic frontiers, scene graph, spatial reasoning]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

State-of-the-art object navigation methods rely on data-driven approaches (RL, imitation learning) that are costly to train, difficult to debug, and lack transferability and interpretability.

## Key idea

A modular, training-free solution that builds a structured scene representation via V-SLAM (2D occupancy map + semantic point cloud + spatial scene graph), then injects semantic knowledge into geometric frontier exploration by propagating language priors on the scene graph to identify the most promising frontier to search.

## Method

(1) Build structured scene representation: 2D occupancy map, semantic point cloud, spatial scene graph. (2) Propagate semantics on scene graph using language priors and scene statistics (e.g., "fridge is likely in kitchen"). (3) Select frontier with highest semantic relevance to the goal object. Fully modular — no training required.

## Results

Strong performance on Gibson benchmark, outperforming previous training-free methods. Competitive with trained methods while providing interpretability.

## Limitations

Relies on accurate V-SLAM. Language prior propagation may fail in atypical room layouts. No adaptation to novel environments beyond prior knowledge.

## Open questions

- How does language prior quality affect success rate in unusual scenes?
- Can the approach be extended to multi-step goal navigation?

## My take

An important counterpoint to the trend of ever-larger trained models. The scene graph + frontier semantic propagation is elegant and interpretable. The training-free constraint forces clever use of prior knowledge.

## Related

- [[scene-graph]]
- [[object-goal-navigation]]
- [[zero-shot-navigation]]
