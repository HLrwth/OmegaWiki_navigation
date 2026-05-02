---
title: "GNN policies on 3D scene graphs outperform visuomotor baselines for object search navigation"
slug: "gnn-scene-graph-policies-outperform-visuomotor-nav"
tags: [scene-graph, GNN, navigation, reinforcement-learning, multi-object-search]
confidence: 0.75
status: supported
source_papers:
  - hierarchical-representations-explicit-memory-learning-effective
date_added: 2026-05-01
---

## Statement

A reinforcement learning policy operating on 3D scene graph embeddings (via GNN) with explicit per-node trajectory memory outperforms commonly used visuomotor navigation policies on multi-object search tasks, showing improved long-term memory use.

## Evidence

- `{source: hierarchical-representations-explicit-memory-learning-effective, type: supports}` — Outperforms visuomotor baselines on multi-object search in simulation; ablations confirm hierarchical information and trajectory memory contribute.

## Counter-evidence

None recorded. Evaluation is simulation-only.

## Linked ideas

## Open questions

- Does the advantage hold when scene graph quality degrades from noisy real-world perception?
