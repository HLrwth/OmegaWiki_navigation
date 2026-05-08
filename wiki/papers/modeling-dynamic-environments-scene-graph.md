---
title: "Modeling Dynamic Environments with Scene Graph Memory"
slug: modeling-dynamic-environments-scene-graph
arxiv: "2305.17537"
venue: ICML
year: 2023
tags: [scene-graph, dynamic-environments, object-navigation, graph-neural-network, embodied-ai, temporal-reasoning]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "0278202debed0ddf74a17eedeaa6100eee042242"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 21
keywords: [Scene Graph Memory, SGM, Node Edge Predictor, NEP, dynamic household, link prediction, partial observability]
domain: Robotics
code_url: "http://www.scenegraphmemory.com"
cited_by: []
---

## Problem

Embodied agents searching for objects in household environments must reason under partial observability when objects change location over time (dynamic scenes). Existing object navigation methods assume static scenes or require full environment knowledge. The core challenge is predicting where objects are likely to be based on incomplete, temporally-varying scene graph observations.

## Key idea

Pose dynamic object search as **link prediction on partially observable dynamic graphs**: a scene graph where rooms and objects are nodes and relationships are edges, but only parts of this graph are observable at any time step. The proposed **Scene Graph Memory (SGM)** accumulates the agent's observations over time, and a **Node Edge Predictor (NEP)** neural network reads from the SGM to predict current object locations, enabling efficient search decisions.

## Method

1. **Scene Graph Memory (SGM)**: A state representation that tracks all observations the agent has seen, maintaining temporal history of object-room edges and their changes.
2. **Node Edge Predictor (NEP)**: A GNN+Transformer architecture that processes the SGM to produce posterior probabilities over object locations (link presence predictions).
3. **Dynamic House Simulator**: A new benchmark that generates household environments with diverse object movement patterns (objects move between rooms following semantic patterns).
4. At each step, the agent uses NEP predictions to guide navigation decisions toward most likely object locations.

## Results

- NEP outperforms baselines on Dynamic House Simulator in both scene adaptability and accuracy across diverse object movement dynamics
- Demonstrates the value of maintaining temporal scene graph memory for object search in dynamic environments

## Limitations

- Evaluated only in simulation; real-world perception errors not addressed
- SGM requires accurate incremental scene graph updates from perception
- Assumes a fixed set of rooms and object categories

## Open questions

- How to build reliable SGM from noisy perception in real environments?
- Can temporal link prediction generalize to open-vocabulary object categories?
- How to handle objects being added/removed (not just relocated)?

## My take

A clean formulation of dynamic object search as temporal link prediction on scene graphs. The SGM representation is well-motivated and the NEP architecture is well-suited. This is a foundational paper for the scene graph memory research thread in this wiki. Strong match to the core research interest.

## Related

- [[scene-graph]] — core graph representation used for SGM
- [[scene-graph-memory]] — primary research topic area
