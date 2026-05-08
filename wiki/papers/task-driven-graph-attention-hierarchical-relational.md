---
title: "Task-Driven Graph Attention for Hierarchical Relational Object Navigation"
slug: "task-driven-graph-attention-hierarchical-relational"
arxiv: "2306.09484"
venue: "ICRA"
year: 2023
tags: [scene-graph, object-navigation, graph-neural-networks, hierarchical-reasoning, reinforcement-learning]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "3e8efd43ba6682fbbff7de46b01b6c58c507ecf2"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 2
keywords: [hierarchical relational navigation, scene graph, GNN, task-driven attention, HRON]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Hierarchical relational object navigation (HRON) requires finding objects specified by logical predicates in a hierarchical structure (object → furniture → room). This demands efficient representation for reasoning about object relations, partial observability, and long-horizon planning.

## Key idea

Scene graphs are the best-suited representation for HRON (vs. images or 2D maps). A GNN with integrated task-driven attention mechanism processes scene graphs as input, enabling the agent to focus on goal-relevant subgraphs and learn efficient navigation policies.

## Method

The scene graph encodes detected objects and their spatial/semantic relations. A GNN backbone with task-driven attention weights graph nodes/edges based on their relevance to the current hierarchical goal (e.g., "find apple on table in kitchen"). Trained via RL. Ablation studies confirm superiority of scene graph input over image/map-based inputs.

## Results

Better scalability and learning efficiency than SOTA baselines on HRON tasks in large home environments. Improved long-term memory and hierarchical goal guidance demonstrated empirically.

## Limitations

Requires an accurate scene graph as input. Limited to environments where spatial hierarchies (object/furniture/room) are well-defined. RL training is still required.

## Open questions

- Can task-driven attention generalize to novel hierarchical goal structures unseen at training time?
- How does the approach scale to very large graphs?

## My take

A principled demonstration that scene graphs + task-driven GNN attention is superior to flat representations for hierarchical navigation. The task-driven attention mechanism is an elegant way to handle partial observability in hierarchical goals.

## Related

- [[scene-graph]]
- [[object-goal-navigation]]
- [[topological-map]]
