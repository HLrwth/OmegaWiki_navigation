---
title: "Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation"
slug: hierarchical-open-vocabulary-3d-scene-graphs
arxiv: ""
venue: RSS
year: 2024
tags: [scene-graph, 3D-scene-graph, open-vocabulary, hierarchical, robot-navigation, VLM, embodied-ai, CV]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "fe2a745db1cc37dfb9f8dbe9106e702a75766379"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 222
keywords: [HOV-SG, hierarchical open-vocabulary, 3DSG, floor-room-object hierarchy, Voronoi graph, multi-story, language-grounded navigation]
domain: Robotics
code_url: "https://hovsg.github.io"
cited_by: []
---

## Problem

Dense open-vocabulary robot maps enrich geometry with CLIP features but scale poorly to large multi-floor environments and cannot handle abstract language queries beyond object-level descriptions. A structured, hierarchical representation that supports both fine-grained and high-level language queries for long-horizon navigation is needed.

## Key idea

HOV-SG: a hierarchical open-vocabulary 3D scene graph with a **floor → room → object** hierarchy. Each level is enriched with open-vocabulary features from vision foundation models. A cross-floor Voronoi graph enables robot traversal between floors. This 3-level hierarchy supports language queries at any granularity and reduces representation size by 75% vs. dense maps.

## Method

1. **Open-Vocabulary 3D Mapping**: Use foundation model features (CLIP) to obtain segment-level open-vocabulary 3D maps.
2. **3DSG Hierarchy Construction**: Group segments into rooms, rooms into floors; each level gets open-vocabulary features.
3. **Cross-Floor Voronoi Graph**: Connect floor levels via a navigable topological graph for multi-story traversal.
4. **Language Grounding**: Query at any hierarchy level (find "kitchen on floor 2", "red mug in kitchen") using open-vocabulary feature similarity.

## Results

- Surpasses previous baselines in open-vocabulary semantic accuracy at object, room, and floor levels across 3 datasets
- 75% reduction in representation size vs. dense open-vocabulary maps
- Successful long-horizon language-conditioned navigation in real-world multi-story environments

## Limitations

- Requires full environment scan before navigation (not fully online)
- Scene graph construction depends on segmentation quality
- Multi-story environments require stairway detection for Voronoi graph

## Open questions

- Can HOV-SG be built incrementally online during navigation?
- How does performance degrade with noisy segmentation?

## My take

One of the strongest 3DSG papers for navigation. The floor-room-object hierarchy is practically motivated and the 75% size reduction is significant. Cross-floor Voronoi enables practical multi-story navigation. The open-vocabulary feature attachment at each hierarchy level is a key insight. Important reference for the scene graph + navigation research thread.

## Related

- [[scene-graph]] — core hierarchical 3DSG representation
- [[open-vocabulary-perception]] — uses open-vocabulary foundation model features
- [[topological-map]] — cross-floor Voronoi graph for navigation
- [[scene-graph-memory]] — primary research topic
- [[cross-layer-consistency-between-topological-semantic]] — claim weakly supported by HOV-SG's hierarchical layer structure
