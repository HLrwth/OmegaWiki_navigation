---
title: "Scene Graph Memory for Navigation"
tags: [scene-graph, memory, embodied-ai, 3D-representation, robotics]
my_involvement: main-focus
sota_updated: 2026-04-25
key_venues: [CVPR, ICCV, CoRL, IROS, RSS]
related_topics:
  - vision-language-navigation
  - object-goal-navigation
key_people: []
---

## Overview

Scene graphs represent environments as graphs where nodes are objects (or regions) and edges are spatial or semantic relations. Used as long-term memory during navigation, they allow agents to query "where is the chair near the table?" without revisiting locations, support LLM-based reasoning over structured representations, and enable incremental updates as new observations arrive.

3D scene graphs extend 2D scene graphs by grounding nodes in metric 3D space, enabling spatial reasoning (proximity, containment, viewpoint). Online construction from posed RGB-D streams is an active research challenge.

## Timeline

- **2020–2021**: Hierarchical 3D scene graphs for robot task planning (Armeni et al., 2019); semantic message passing (Kurenkov et al., 2021)
- **2022–2023**: Task-driven scene graphs for navigation; ConceptGraphs open-vocabulary construction
- **2023–2024**: SayPlan (LLM planning over 3D scene graphs); SG-Nav (online prompting); language-grounded dynamic graphs
- **2025–2026**: RAG-augmented 3D scene graphs; memory-free map approaches; scene graph memory for manipulation

## Seminal works

- Armeni et al. (2019) — 3D scene graph definition for buildings
- [[conceptgraphs-open-vocabulary-3d-scene-graphs]] (Gu et al., 2023) — open-vocabulary 3D scene graphs from CLIP+SAM
- SayPlan (Iyer et al., 2023) — LLM task planning over 3D scene graphs
- SG-Nav (Li et al., 2024) — online 3D scene graph prompting for zero-shot object navigation
- Scene Graph Memory (Kurenkov et al., 2023) — dynamic scene graph as agent memory

## SOTA tracker

Best results on ObjectNav benchmarks now achieved by methods combining open-vocabulary scene graphs with LLM-based spatial reasoning.

## Open problems

- Real-time online scene graph construction from monocular or RGB-D streams
- Handling dynamic objects (people, moved furniture) in the graph
- Efficient graph diffing and partial updates
- Graph-conditioned instruction following without explicit re-construction

## My position

Scene graphs provide the right inductive bias for long-term navigation memory: they are compact, queryable, and naturally aligned with language. The key open challenge is construction speed and robustness under partial observation.

## Research gaps

- Lightweight scene graph construction without depth sensors
- Cross-session graph reuse and incremental merging
- Integration of scene graph memory with VLA action prediction heads

## Key people
