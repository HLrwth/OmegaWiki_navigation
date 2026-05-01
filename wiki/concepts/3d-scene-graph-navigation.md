---
title: "3D Scene Graph for Navigation"
aliases: ["scene graph navigation", "3D scene graph", "hierarchical scene graph"]
tags: ["scene-graph", "navigation", "spatial-reasoning", "hierarchical"]
maturity: active
key_papers: ["kurenkov-et-al-2021-semantic"]
first_introduced: "2019"
date_updated: "2026-04-30"
related_concepts: ["neural-message-passing-for-graphs"]
---

## Definition

A 3D scene graph is a hierarchical data structure that represents an indoor environment as a graph with nodes for semantic entities (regions, rooms, objects) and edges encoding spatial relationships (containment, adjacency, proximity). Used in navigation and search tasks to enable agents to reason about environment structure at multiple abstraction levels simultaneously.

## Intuition

Rather than treating a space as a flat set of objects, a scene graph captures the nested spatial structure: a building contains floors, which contain rooms, which contain furniture, which may contain smaller objects. This hierarchy mirrors how humans naturally reason about and search environments.

## Formal notation

$G = (V, E)$ where $V = V_\text{rooms} \cup V_\text{containers} \cup V_\text{objects}$ and $E$ encodes containment/adjacency relations. Each node $v_i$ has a feature vector $\mathbf{f}_i$ encoding visual, geometric, and semantic properties.

## Variants

- **Semantic scene graphs**: focus on object categories and relationships (e.g., "chair near table")
- **Metric scene graphs**: include geometric properties (position, size, bounding boxes)
- **Dynamic scene graphs**: updated incrementally as the agent explores

## Comparison

Vs. occupancy maps: richer semantic structure but requires more complex inference. Vs. object detection lists: captures spatial relationships and hierarchy.

## When to use

When the navigation task requires multi-level spatial reasoning (room → object), semantic commonsense (what objects co-occur), or planning over structured environments.

## Known limitations

- Constructing accurate scene graphs from raw sensor data (RGB-D, LiDAR) is non-trivial
- Graph size grows with environment complexity; inference cost scales accordingly
- Assumes relatively static environments

## Open problems

- Online scene graph construction during navigation without pre-given layouts
- Handling uncertainty and partial observability in the graph
- Scaling to building-scale environments

## Key papers

- [[kurenkov-et-al-2021-semantic]]

## My understanding

Scene graphs are a natural fit for hierarchical navigation tasks but the gap between synthetic benchmarks and real-world deployment remains significant due to perception challenges.
