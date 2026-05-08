---
title: "Hierarchical Representations and Explicit Memory: Learning Effective Navigation Policies on 3D Scene Graphs"
slug: "hierarchical-representations-explicit-memory-learning-effective"
arxiv: "2108.01176"
venue: "IROS"
year: 2022
tags: [scene-graph, navigation, reinforcement-learning, GNN, hierarchical-memory, embodied-ai]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "a448f2c17b0607a13eabcf5be433c366f759af88"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 89
keywords: [3D scene graph, navigation policy, GNN, hierarchical representation, RL, multi-object search]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Navigation policies trained on raw sensor data (RGB) or mid-level abstractions (depth, 2D segmentation) must implicitly learn 3D scene structure. High-level representations like 3D scene graphs explicitly encode geometry, topology, and semantics — but how to effectively use them for policy learning is unexplored.

## Key idea

A reinforcement learning framework that uses 3D scene graphs as input to a graph neural network (GNN) policy. The GNN embeds the scene graph into an agent-centric feature space, retaining trajectory memory per node. Maps scene graphs to platform-agnostic navigation actions.

## Method

GNN architecture: processes 3D scene graph with node features (occupancy, semantic content) and trajectory history memory per node. Output: discrete navigation actions (go straight, turn left, etc.). Trained with RL in simulation for multi-object search. Evaluated against visuomotor baselines.

## Results

Outperforms commonly used visuomotor navigation policies on challenging multi-object search. Shows improved long-term memory and effective use of hierarchical scene graph information.

## Limitations

Requires complete 3D scene graph as input — assumes map-building preprocessing. Evaluation in simulation only; no real-world experiments. Closed-vocabulary scene graph.

## Open questions

- Can this approach scale to open-vocabulary 3D scene graphs (e.g., from ConceptGraphs)?
- How does policy performance degrade as scene graph size grows?

## My take

An important bridge between 3D scene graph representations and policy learning. The GNN approach for embedding scene graphs is principled. Precursor to open-vocabulary approaches.

## Related

- [[scene-graph]]
- [[topological-map]]

## Claims

- supports: [[gnn-scene-graph-policies-outperform-visuomotor-nav]]
