---
title: "GRID: Scene-Graph-based Instruction-driven Robotic Task Planning"
slug: grid-scene-graph-based-instruction-driven
arxiv: "2309.07726"
venue: NeurIPS
year: 2024
tags: [scene-graph, task-planning, robotics, LLM, GNN, instruction-following, embodied-ai]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "b05d5ae30174f9c9a4b51660d15370f113dc9c40"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 45
keywords: [GRID, scene graph, instruction-driven, GAT, GNN, robot task planning, bi-cross-attention]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Robot task planning from natural language instructions requires grounding instruction semantics to the current scene state and robot capabilities. Pure language model approaches lack structural scene understanding; pure visual approaches lack language flexibility. A model that tightly integrates instruction semantics with scene graph structure is needed.

## Key idea

GRID uses a shared-weight LLM to encode instructions, robot state graph, and scene graph; two GAT (Graph Attention Network) modules extract structural features; a **feature enhancer** reinforces overlapping semantics between instruction and graphs; a task decoder predicts (action, object) pairs at each planning stage.

## Method

1. **Input Triad**: (instruction I, robot graph r^t, scene graph s^t) at each planning stage t.
2. **Feature Extraction**: LLM text backbone encodes all three inputs; two GATs extract structural features from robot and scene graphs.
3. **Feature Enhancer**: Bi-cross-attention between instruction and graph features to reinforce shared semantic information.
4. **Task Decoder**: Predicts next (action, object_id) pair from combined features.
5. **Dataset**: Simulation and real-robot evaluation on instruction-following task planning.

## Results

- Demonstrates effective instruction-driven task planning using scene graph representation
- Evaluated on both simulation and real-robot settings
- Scene graph provides structural grounding advantage over text-only instruction following

## Limitations

- Requires clean scene graph as input (perception not fully addressed)
- Dataset created in simulation; sim-to-real gap analysis limited
- Task planning evaluated on relatively simple instruction structures

## Open questions

- How does performance scale with more complex multi-step instructions?
- Can GRID be extended to open-vocabulary object categories?

## My take

A solid integration of GNN-based scene graph reasoning with LLM instruction encoding for robot task planning. The bi-cross-attention feature enhancer is a useful component for instruction-graph grounding. Good complement to SayPlan and learning-based task planning approaches.

## Related

- [[scene-graph]] — core representation for robot state and environment
- [[scene-graph-memory]] — related research area
