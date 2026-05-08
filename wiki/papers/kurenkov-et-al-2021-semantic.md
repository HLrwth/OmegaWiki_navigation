---
title: "Semantic and Geometric Modeling with Neural Message Passing in 3D Scene Graphs for Hierarchical Mechanical Search"
slug: "kurenkov-et-al-2021-semantic"
arxiv: "2012.09238"
venue: "ICRA"
year: 2021
tags: ["scene-graph", "object-search", "neural-message-passing", "hierarchical-navigation", "robotics"]
importance: 3
date_added: "2026-04-30"
source_type: tex
s2_id: "905f9536e1ed6dd3f9e94aab6a44bc7c8c2445a1"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 113
keywords: ["3D scene graph", "neural message passing", "hierarchical mechanical search", "semantic reasoning", "geometric reasoning", "object search"]
domain: "Robotics"
code_url: "https://ai.stanford.edu/mech-search/hms"
cited_by: []
---

## Problem

Searching for objects in indoor organized environments (homes, offices) requires combining semantic and geometric information across multiple spatial hierarchy levels (room → container → object). Prior approaches reason about only semantics or geometry at a single level, ignoring the hierarchical, multi-level nature of the search problem.

## Key idea

Represent the search environment as a 3D scene graph capturing hierarchical structure (rooms, containers, objects) and use **neural message passing** (HMS) to propagate visual, geometric, and linguistic information across graph layers. This lets the agent simultaneously exploit room-level context, container-level semantics, and object-level geometry to guide search decisions.

## Method

- **3D Scene Graph**: nodes represent rooms, containers, and objects; edges encode spatial containment and adjacency
- **Neural Message Passing**: vectors embedding visual features, geometric properties (size), and linguistic descriptions are passed along edges; aggregated representations inform action selection at each hierarchy level
- **Hierarchical Mechanical Search (HMS)**: policy selects (1) which room to enter, (2) which container to open, (3) which occluding objects to remove — each decision conditioned on the scene graph state
- Trained on 1,000 synthetic 3D scene graphs; evaluated on 500 novel graphs with dense object placements

## Results

- HMS significantly outperforms baselines (pure-semantic and pure-geometric agents) on finding target objects in novel 3D scene graphs
- Approaches oracle policy performance in median number of actions required
- Demonstrates effective information fusion across hierarchy levels (e.g., same container type behaves differently in different rooms)

## Limitations

- Assumes agent is given the full layout and storage locations a priori (no exploration/mapping)
- Evaluated only on synthetic 3D scene graphs, not real robot deployments
- Mechanical search (physical object removal) adds complexity not present in standard object-goal navigation

## Open questions

- Can HMS generalize to real-world robot deployments with noisy perception?
- How does performance scale as the scene graph grows (more rooms, containers, objects)?
- Can the approach be extended to handle dynamic environments where objects move?

## My take

A clean demonstration that scene graphs with neural message passing can capture multi-level semantic and geometric context for object search. The hierarchical structure is well-motivated and the results are convincing on synthetic benchmarks, though real-world transfer remains an open challenge.

## Related

- [[3d-scene-graph-navigation]] (concept)
- [[neural-message-passing-for-graphs]] (concept)
