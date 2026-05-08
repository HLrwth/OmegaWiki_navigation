---
title: "Visual Language Maps for Robot Navigation"
slug: vlmaps-visual-language-maps-robot
arxiv: ""
venue: ICRA
year: 2023
tags: [VLM, navigation, semantic-map, open-vocabulary, CLIP, robotics, embodied-ai, language-grounded-navigation]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "c305ab1bdba79442bec72ec7f5c5ee7c49c2a566"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 566
keywords: [VLMaps, visual-language map, CLIP features, 3D reconstruction, spatial language indexing, multi-robot, obstacle map]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Open-vocabulary models like CLIP enable matching images to arbitrary language goals, but this is spatially imprecise (no map). Geometric maps lack language-based indexing. Combining language-based goal specification with precise spatial localization requires a new map representation.

## Key idea

VLMaps: a spatial map that fuses **pre-trained CLIP visual-language features** with a 3D reconstruction of the world. The map supports natural language indexing (query by text, get spatial location) without additional labeled data. Combined with LLMs, VLMaps translates natural language commands into **spatial open-vocabulary navigation goals** directly localized in the map, including spatial relations ("between sofa and TV", "3 meters right of chair").

## Method

1. **Map Construction**: Explore environment, fuse CLIP features per-pixel with 3D reconstruction (point cloud or voxel grid).
2. **Language Indexing**: Query map with text description to get spatial location via CLIP similarity scoring.
3. **LLM Integration**: LLM translates complex language commands into a sequence of open-vocabulary spatial goals.
4. **Multi-Robot Sharing**: VLMap can be shared among robots with different embodiments; each generates embodiment-specific obstacle maps on-the-fly.

## Results

- Enables navigation with more complex spatial language instructions than existing methods
- Works in both simulation and real-world environments
- Supports multi-robot navigation with shared linguistic map

## Limitations

- Map construction requires prior exploration (not fully online for navigation)
- CLIP's spatial grounding may fail for uncommon scene elements
- Language-to-location translation depends on LLM reasoning quality for complex spatial relations

## Open questions

- Can VLMaps be constructed incrementally during navigation?
- How does feature fidelity degrade over time with map updates?

## My take

An important conceptual contribution — using VLM features as a map layer enables a natural language interface to precise spatial location. The spatial language queries (between sofa and TV) go beyond prior work. The multi-robot sharing capability is practically valuable. Highly relevant to open-vocabulary navigation.

## Related

- [[open-vocabulary-perception]] — VLMaps uses CLIP for open-vocabulary spatial grounding
- [[topological-map]] — spatial map is complementary to topological approaches
- [[vision-language-navigation]] — enables more complex language-conditioned navigation
