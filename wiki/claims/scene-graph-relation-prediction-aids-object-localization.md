---
title: "3D scene graph relation prediction aids unobserved object localization"
slug: "scene-graph-relation-prediction-aids-object-localization"
status: weakly_supported
confidence: 0.65
tags: [scene-graph, object-navigation, spatial-reasoning]
domain: Robotics
source_papers: ["ying-et-al-2024-rp"]
evidence:
  - source: "ying-et-al-2024-rp"
    type: supports
    strength: moderate
    detail: "GNN-based relation prediction on 3D scene graphs outperforms co-occurrence probability baselines on 3RScan and real-world object search tasks."
conditions: "Assumes pre-built 3D scene graph and accurate object detection."
date_proposed: 2026-04-30
date_updated: 2026-04-30
---

## Statement

Predicting spatial relations in 3D scene graphs enables more targeted search for unobserved objects than flat co-occurrence probability models.

## Evidence summary

Primary evidence from [[ying-et-al-2024-rp]]: outperforms probabilistic baselines on 3RScan and real robot experiments.

## Conditions and scope

Holds for indoor domestic environments with pre-built 3D scene graphs.

## Linked ideas

## Open questions

- Does the advantage hold when scene graphs are built incrementally?
