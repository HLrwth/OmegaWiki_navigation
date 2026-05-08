---
title: "CausalNav: A Long-term Embodied Navigation System for Autonomous Mobile Robots in Dynamic Outdoor Scenarios"
slug: causalnav-long-term-embodied-navigation-system
arxiv: ""
venue: "IEEE RA-L"
year: 2026
tags: [scene-graph, RAG, outdoor-navigation, dynamic-environments, LLM, embodied-ai, autonomous-vehicles]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "62b1f3af1f716e132070d147c6483530762e6b54"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 3
keywords: [CausalNav, Embodied Graph, multi-level scene graph, RAG, outdoor navigation, dynamic objects, temporal window update]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Language-guided navigation in large-scale outdoor environments is challenging due to: (1) semantic reasoning at multiple granularities (city-level to object-level), (2) dynamic objects (vehicles, pedestrians) changing the scene, and (3) need for long-term stability across varying conditions. Indoor-focused scene graph methods do not transfer directly to outdoor scenarios.

## Key idea

CausalNav introduces the **Embodied Graph**: a multi-level semantic scene graph built with LLMs that hierarchically integrates coarse-grained map data (city/road level) with fine-grained object entities. The Embodied Graph serves as a **RAG knowledge base** for open-vocabulary semantic navigation and long-range planning. Dynamic objects are explicitly handled; the graph is continuously updated within a temporal window.

## Method

1. **Embodied Graph Construction**: LLM-guided multi-level semantic scene graph integrating offline map data with real-time object detection.
2. **Hierarchical Structure**: Coarse-grained road/district level + fine-grained object entities, enabling queries at any granularity.
3. **RAG-based Planning**: Use Embodied Graph as retrieval knowledge base; retrieve relevant subgraphs for LLM planning queries.
4. **Dynamic Object Handling**: Explicit tracking of dynamic objects (vehicles, pedestrians) in both graph construction and planning.
5. **Temporal Window Update**: Continuously update graph within a temporal window to reflect recent environment changes.

## Results

- Superior robustness and efficiency in both simulation and real-world outdoor navigation settings
- Demonstrates practical long-term navigation in dynamic outdoor environments
- Handles open-vocabulary queries across multiple spatial granularities

## Limitations

- First paper on outdoor scene graph navigation; evaluation settings may be relatively contained
- Integration with standard HD map infrastructure not fully explored
- Temporal window update strategy may not handle all dynamic events

## Open questions

- How does Embodied Graph scale to city-wide navigation?
- Can it be integrated with GNSS and HD maps for autonomous driving applications?

## My take

An interesting extension of scene graph navigation to outdoor dynamic environments. The hierarchical multi-level graph with temporal updates addresses a real gap in the scene graph memory literature. The RAG-based approach is consistent with the broader trend of using retrieval for navigation context. Important for autonomous vehicle and outdoor robot applications.

## Related

- [[scene-graph]] — Embodied Graph is a multi-level outdoor scene graph
- [[scene-graph-memory]] — primary research area
- [[saynav-grounding-large-language-models-dynamic]] — related LLM+scene graph for indoor navigation
