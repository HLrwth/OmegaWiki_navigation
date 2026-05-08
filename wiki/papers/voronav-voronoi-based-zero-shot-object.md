---
title: "VoroNav: Voronoi-based Zero-shot Object Navigation with Large Language Model"
slug: voronav-voronoi-based-zero-shot-object
arxiv: "2401.02695"
venue: ICML
year: 2024
tags: [zero-shot-navigation, object-navigation, LLM, Voronoi, semantic-map, embodied-ai, navigation]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "2653cf21108048bdc9300e7c8daf27461b91f98c"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 86
keywords: [VoroNav, Voronoi graph, zero-shot object navigation, ZSON, LLM, semantic map, HM3D, HSSD]
domain: Robotics
code_url: "https://voro-nav.github.io"
cited_by: []
---

## Problem

Zero-shot object navigation (ZSON) requires agents to find novel object categories in unseen environments without task-specific training. Frontier-based exploration methods lack semantic awareness; prior LLM-based methods struggle to convert semantic reasoning into efficient navigation plans.

## Key idea

VoroNav extracts a **Reduced Voronoi Graph** from a real-time semantic map to identify exploratory paths and planning nodes. It generates **text-based descriptions of paths and farfield images** that LLMs can interpret, then uses LLM commonsense reasoning to select navigation waypoints. The combination of topological graph structure with language-accessible descriptions bridges semantic reasoning and efficient physical navigation.

## Method

1. **Real-time Semantic Mapping**: Build a 2D semantic map from RGB-D observations.
2. **Reduced Voronoi Graph**: Extract a topological path structure from the semantic map, identifying free-space centerlines and branching points as planning nodes.
3. **Path + Farsight Descriptions**: Generate natural language descriptions of available paths and long-range visual information at each node.
4. **LLM Waypoint Selection**: Feed descriptions to an LLM for commonsense reasoning about which path to follow toward the target object category.

## Results

- HM3D: +2.8% Success, +3.7% SPL over previous ZSON methods
- HSSD: +2.6% Success, +3.8% SPL improvement
- Additional metrics on obstacle avoidance and perceptual efficiency confirm improvements

## Limitations

- Requires real-time semantic mapping and Voronoi extraction (computational overhead)
- LLM reasoning may fail for unusual object-room associations
- No explicit memory of negative observations (where objects were NOT found)

## Open questions

- Can Voronoi-based exploration be combined with scene graph memory for better object tracking?
- How does performance scale with more complex multi-room environments?

## My take

Clever use of Voronoi graph topology as an interface between geometric mapping and LLM semantic reasoning. The path+farsight description approach is a practical way to provide LLMs with spatially grounded navigation context. Solid benchmark improvements over prior ZSON methods.

## Related

- [[topological-map]] — Voronoi graph is a form of topological map over free space
- [[zero-shot-navigation]] — primary research topic
- [[object-goal-navigation]] — specific task domain
