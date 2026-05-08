---
title: "Scene Graph"
aliases: ["3D scene graph", "semantic scene graph", "spatial scene graph", "scene graph navigation", "hierarchical scene graph"]
tags: [scene-graph, 3D-representation, knowledge-graph, embodied-ai, navigation, spatial-reasoning, hierarchical]
maturity: active
key_papers:
  - conceptgraphs-open-vocabulary-3d-scene-graphs
  - hierarchical-open-vocabulary-3d-scene-graphs
  - dynamic-open-vocabulary-3d-scene-graphs
  - language-grounded-dynamic-scene-graphs-mobile
  - sg-nav-online-3d-scene-graph
  - sayplan-grounding-large-language-models-using
  - modeling-dynamic-environments-scene-graph
  - rag-3dsg-enhancing-3d-scene-graphs
  - task-driven-graph-attention-hierarchical-relational
  - msgnav-3d-scene-graphs
  - omnivln-omnidirectional-3d-perception
  - sysnav-multi-level-cooperation
first_introduced: "Armeni et al. 2019 (3D scene graphs for buildings)"
date_updated: 2026-05-02
related_concepts:
  - open-vocabulary-perception
  - topological-map
  - cognitive-memory-graph
  - navigation-world-model
---

## Definition

A scene graph is a structured representation of an environment as a graph G = (V, E) where nodes V are objects or spatial regions and edges E encode typed relations — spatial (near, on, inside, above) or semantic (part-of, interacts-with). In **3D scene graphs**, nodes are grounded in metric space, carrying 3D bounding boxes and visual embeddings.

Formally:
- **V = {v_i}**: nodes with attributes — semantic label, 3D centroid, bounding box, visual/language embedding
- **E = {(v_i, r_ij, v_j)}**: directed typed edges with relation label r_ij
- **Hierarchical extension**: abstraction levels — objects → containers → rooms → floors → building

## Why Scene Graphs for Navigation

Scene graphs solve a core weakness of recurrent or attention-based memory: they **persist structured world state across the full trajectory** in a form that supports both geometric and semantic queries.

Key advantages over other memory forms:
- **Queryable in natural language** — "where is the mug?" returns a 3D location + relational context without replaying history
- **LLM-compatible** — serialized as text, scene graphs are compact enough for LLM context windows, enabling language-level reasoning over the map
- **Incrementally updatable** — new observations modify affected nodes rather than rebuilding the entire representation
- **Explicitly relational** — edges encode *structure* (the mug is on the table, which is in the kitchen), not just co-occurrence

## Variants

| Variant | Description | Representative work |
|---------|-------------|---------------------|
| **Open-vocabulary** | Nodes labeled with CLIP embeddings, not fixed class ontology | ConceptGraphs (Gu et al., 2024) |
| **Hierarchical** | Multi-level abstraction: object → room → floor | HOV-SG (Werby et al., 2024) |
| **Dynamic** | Local update on change detection rather than full rebuild | DovSG; Language-Grounded Dynamic SG |
| **Relation-predicted** | Spatial/semantic edges inferred by a learned GNN | RP-SG |
| **RAG-augmented** | Retrieval-augmented generation over SG nodes for LLM planning | RAG-3DSG |
| **Task-driven** | Graph attention focused on task-relevant subgraph | Task-Driven Graph Attention |
| **Multi-modal edge** | Object nodes plus preserved image evidence on edges, so a VLM can inspect relations visually instead of trusting text-only edge labels | [[msgnav-3d-scene-graphs]] |
| **Omnidirectional DSG** | Five-layer mesh-object-place-room-building graph built from rotating LiDAR and panoramic vision, then serialized into 3D octant prompts for token-efficient navigation | [[omnivln-omnidirectional-3d-perception]] |
| **Room-viewpoint-object graph** | Rooms, representative viewpoints, and object detections form a heterogeneous graph for ObjectNav; VLM calls are reserved for room-level semantic decisions and relation checks | [[sysnav-multi-level-cooperation]] |

## Construction Pipeline

1. **Instance segmentation** — SAM or open-vocabulary detector per RGB frame
2. **3D fusion** — lift 2D masks to 3D via posed RGB-D; cross-frame association by IoU or feature similarity
3. **Semantic tagging** — CLIP or LLaVA assigns language descriptions and visual embeddings per node
4. **Relation extraction** — spatial relations computed geometrically (proximity, containment); semantic relations via LLM prompting
5. **Online update** — change detection triggers local node modification; unaffected subgraph preserved

## 2026 Landscape: Pure vs. Hybrid

Scene graphs and [[topological-map|topological maps]] are complementary, not competing. The cleanest cut of the field is which papers commit to one layer vs. both — the hybrid bucket is the fastest-growing in 2025–2026.

| Pure topological | Pure scene graph | Hybrid (both layers) |
|------------------|------------------|----------------------|
| [[vint-foundation-model-visual-navigation]], [[gnm-general-navigation-model-drive-any]], [[embodied-navigation-foundation-model]] (foundation-model navigation) | [[conceptgraphs-open-vocabulary-3d-scene-graphs]], [[sayplan-grounding-large-language-models-using]], [[sg-nav-online-3d-scene-graph]] (LLM planning over SGs) | [[hierarchical-open-vocabulary-3d-scene-graphs]], [[fsr-vln-fast-slow-reasoning-vision]], [[robohop-topological-navigation]], [[chen-et-al-2024-mapgpt]], [[sysnav-multi-level-cooperation]] |

Pure scene-graph systems dominate current LLM-driven research output for object-centric tasks (REVERIE, ObjectNav, mobile manipulation). Pure-topological systems dominate cross-embodiment foundation-model navigation. Hybrid systems layer the scene graph for "what is at each node" on top of a topological backbone for routing — and exploit inconsistency between the two as a failure-detection signal.

## Role in Closed-Loop FM ↔ SG Reasoning

Scene graphs are the natural memory substrate for bidirectional reasoning between a foundation model and structured environment knowledge:

- **FM → SG queries**: when the foundation model is uncertain about next waypoint, it queries the graph for nearby objects, room identity, or landmark confirmation
- **SG → FM constraints**: graph-derived spatial priors constrain or re-rank the model's candidate actions
- **SG as consistency checker**: if the model's predicted location contradicts the graph state, this signals a navigation error — enabling failure detection without ground-truth feedback

## Key Open Challenges

- **Real-time construction**: current pipelines assume dense RGB-D and offline association; running at robot navigation speed (~5 Hz) requires significantly faster fusion
- **Dynamic environments**: moving objects (people, chairs) invalidate static edge assumptions; dynamic SG approaches handle this via local update windows but remain brittle with rapid change
- **Graph size scaling**: large environments produce large graphs; LLM-querying requires efficient pruning, retrieval, or hierarchical compression
- **Relation accuracy**: LLM-extracted relations are prompt-sensitive and brittle; learned relation predictors (GNNs) are more robust but need labeled training data
- **Sensor dependency**: most methods assume RGB-D; monocular depth estimation degrades metric accuracy substantially
