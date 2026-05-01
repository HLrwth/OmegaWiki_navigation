---
title: "Scene Graph"
aliases: ["3D scene graph", "semantic scene graph", "spatial scene graph"]
tags: [scene-graph, 3D-representation, knowledge-graph, embodied-ai]
maturity: active
key_papers:
  - conceptgraphs-open-vocabulary-3d-scene-graphs
first_introduced: "Armeni et al. 2019 (3D scene graphs for buildings)"
date_updated: 2026-04-25
related_concepts:
  - open-vocabulary-perception
  - topological-map
  - semantic-map
---

Provisional note: seeded from raw/notes or raw/web during /init; pending validation from ingested papers.

## Definition

A scene graph is a structured representation of a scene as a graph G = (V, E) where nodes V are objects (or regions/rooms) and edges E encode spatial relations (near, on, inside, above) or semantic relations (part-of, interacts-with). In 3D scene graphs, nodes are additionally grounded in metric 3D coordinates and can carry visual embeddings.

## Intuition

Scene graphs externalize the "map" of the world into a symbolic, queryable data structure. Rather than asking "what pixels correspond to the chair?", an agent can query "where is the chair?" and get a 3D centroid plus relational context.

## Formal notation

- V = {v_i}: object/region nodes with attributes (label, 3D bbox, visual embedding)
- E = {(v_i, r_ij, v_j)}: directed typed edges with relation label r_ij
- For hierarchical graphs: nodes span multiple abstraction levels (objects → rooms → floors → building)

## Variants

- **2D scene graphs**: object bounding boxes + relations in image space
- **3D scene graphs**: metric grounding, supports spatial queries
- **Dynamic scene graphs**: nodes/edges change over time as the environment evolves
- **Open-vocabulary scene graphs**: nodes labeled with free-form text via CLIP/LLM rather than a fixed ontology

## Comparison

| Representation | Queryable | Compact | Incremental | Language-aligned |
|---|---|---|---|---|
| Point cloud | No | No | Hard | No |
| Voxel grid | Partial | No | Yes | No |
| Topological map | Partial | Yes | Yes | Partial |
| Scene graph | Yes | Yes | Yes | Yes |

## When to use

Use scene graphs when: (1) the agent needs to answer relational spatial queries in natural language, (2) memory must persist across a long trajectory, (3) the environment has discrete object structure.

## Known limitations

- Construction requires reliable object detection and 3D localization
- Graph can grow unboundedly in large environments
- Relations are typically pairwise; higher-order constraints are harder to represent
- Dynamic scenes require efficient update mechanisms

## Open problems

- Real-time incremental construction from monocular cameras
- Differentiable graph querying for end-to-end gradient flow
- Handling object re-identification across revisits

## Key papers
