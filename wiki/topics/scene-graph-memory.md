---
title: "Scene Graph Memory for Navigation"
tags: [scene-graph, memory, embodied-ai, 3D-representation, robotics]
my_involvement: main-focus
sota_updated: 2026-05-02
key_venues: [CVPR, ICCV, CoRL, IROS, RSS, ICRA]
related_topics:
  - vision-language-navigation
  - object-goal-navigation
key_concepts:
  - scene-graph
  - open-vocabulary-perception
  - topological-map
---

## Overview

Scene graph memory is the use of a **dynamically maintained 3D scene graph** as a persistent, queryable long-term memory for a navigating agent. Unlike attention over observation history (which scales poorly) or dense 3D maps (which don't support symbolic queries), scene graphs encode *what objects exist, where they are, and how they relate* in a compact, structured form.

The central insight is that navigation instructions are fundamentally about objects and their spatial relations: "go to the kitchen and find the coffee mug on the counter." A scene graph directly represents this structure in a form that supports both geometric reasoning and language-level queries.

## Why Long-Term Memory Matters

Most VLN agents use recurrent hidden states or attended history tokens. These fail on long-horizon tasks because:
- Recurrent states dilute older observations as trajectory length grows
- Attention over long token sequences is expensive and often misses distant landmarks
- There is no mechanism to **revisit past observations** without replaying the entire trajectory

Scene graph memory solves this: the graph accumulates the entire trajectory's semantic content in O(objects) space, independent of trajectory length.

## Timeline

| Period | Development |
|--------|-------------|
| **2019–2021** | Hierarchical 3D scene graphs for buildings (Armeni et al.); semantic message passing for object navigation |
| **2022–2023** | ConceptGraphs: open-vocabulary 3D SGs from CLIP+SAM; task-driven graph attention; scene graph memory for dynamic environments |
| **2023–2024** | SayPlan: LLM planning over 3D SGs; SG-Nav: online SG prompting; language-grounded dynamic SGs for mobile manipulation |
| **2024–2025** | RAG-3DSG: retrieval-augmented SG querying; HOV-SG: hierarchical scene graphs; FSR-VLN: fast-slow reasoning with scene graph memory |
| **2025–2026** | Closed-loop FM↔SG: bidirectional interaction; memory-free approaches emerge as alternative baseline |

## Key Papers in This Corpus

| Paper | Contribution |
|-------|-------------|
| [[conceptgraphs-open-vocabulary-3d-scene-graphs]] | Open-vocabulary 3D SG via CLIP+SAM; most connected paper in corpus (9 edges) |
| [[hierarchical-open-vocabulary-3d-scene-graphs]] | Multi-level hierarchy (object→room→floor); language-grounded robot navigation |
| [[modeling-dynamic-environments-scene-graph]] | Scene graph with temporal updates for dynamic environments |
| [[sg-nav-online-3d-scene-graph]] | Online SG construction prompting LLMs for zero-shot ObjectNav |
| [[sayplan-grounding-large-language-models-using]] | LLM hierarchical task planning grounded in 3D SGs |
| [[fsr-vln-fast-slow-reasoning-vision]] | Fast-slow reasoning: SG for slow deliberate planning, learned policy for fast execution |
| [[language-grounded-dynamic-scene-graphs-mobile]] | Dynamic SGs that update on change detection for mobile manipulation |
| [[rag-3dsg-enhancing-3d-scene-graphs]] | Retrieval-augmented generation over SG nodes for richer LLM context |

## Scene Graph vs. Other Memory Forms

| Memory type | Strengths | Weaknesses |
|------------|-----------|-----------|
| **Recurrent hidden state** | Compact; no explicit structure needed | Dilutes over long trajectories; not queryable |
| **Observation history (tokens)** | Flexible; captures raw appearance | Quadratic attention cost; no spatial indexing |
| **Topological map** | Lightweight; good for routing | No object-level semantics; hard to query by object type |
| **Semantic/BEV map** | Dense; good for obstacle avoidance | No relational structure; LLM-incompatible |
| **3D scene graph** | Queryable; relational; LLM-compatible | Construction latency; sensor requirements; dynamic scenes |

## Current Open Challenges

1. **Real-time online construction**: SAM+CLIP pipelines run at 1–2 Hz; navigation requires ~10 Hz; gap must be closed through faster models or asynchronous construction
2. **Handling dynamic objects**: most SG methods assume a static world; moving objects (humans, chairs) invalidate edges without explicit change detection
3. **Graph-to-LLM interface**: serializing large graphs to text exceeds LLM context windows; hierarchical retrieval or graph summarization is needed
4. **Metric accuracy from monocular input**: RGB-D assumptions limit deployment; monocular depth adds significant noise to 3D node positions
5. **Relation quality**: LLM-extracted spatial relations are brittle; few labeled datasets exist for training robust relation predictors

## Connection to Your Research

This topic is the **direct foundation** of your closed-loop FM↔SG reasoning direction. The key open question your work addresses: *how should a foundation model interact with the scene graph bidirectionally*, not just read from it one-directionally?

Relevant opportunities:
- SG as **disambiguation oracle** when FM prediction confidence is low
- SG as **failure detector** when observed scene contradicts predicted state
- FM as **active observer** that directs which new regions SG should prioritize reconstructing
