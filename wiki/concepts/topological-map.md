---
title: "Topological Map"
aliases: ["waypoint graph", "navigation graph"]
tags: [navigation, map, embodied-ai, graph]
maturity: stable
key_papers:
  - mc-gpt-empowering-vision-language-navigation
first_introduced: ""
date_updated: 2026-04-25
related_concepts:
  - scene-graph
  - semantic-map
---

Provisional note: seeded from raw/notes or raw/web during /init; pending validation from ingested papers.

## Definition

A topological map represents an environment as a graph where nodes are distinct locations (viewpoints, rooms, waypoints) and edges encode navigability between them. Unlike metric maps, node positions are relational rather than metric. In VLN, panoramic viewpoint graphs (as in Matterport3D) are a canonical topological representation.

## Intuition

The agent does not need to know exact metric positions to navigate — it needs to know "from here, I can go left (kitchen), right (bedroom), or straight (living room)." This graph captures that connectivity compactly.

## Variants

- **Panoramic waypoint graph** (Matterport3D, R2R): nodes = panoramic viewpoints, edges = navigable steps
- **Room-level graph**: nodes = rooms, edges = doorways
- **Semantic topological map**: nodes annotated with semantic observations

## Known limitations

- Does not support metric localization or obstacle avoidance
- Graph must be pre-built or incrementally grown as agent explores

## Open problems

- Online topological map construction in unseen environments
- Merging topological maps across navigation sessions

## Key papers

- [[think-global-act-local-dual-scale]] — DUET builds online topological maps for global action planning in VLN; coarse-scale graph encoding over all map nodes
