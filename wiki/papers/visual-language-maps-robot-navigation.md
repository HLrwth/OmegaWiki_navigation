---
title: "Visual Language Maps for Robot Navigation"
slug: "visual-language-maps-robot-navigation"
arxiv: "2210.05714"
venue: "ICRA"
year: 2023
tags: [vision-language, spatial-map, open-vocabulary, robot-navigation, CLIP]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "c305ab1bdba79442bec72ec7f5c5ee7c49c2a566"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 566
keywords: [VLMaps, visual-language features, 3D reconstruction, natural language navigation, open-vocabulary]
domain: Robotics
code_url: "https://vlmaps.github.io/"
cited_by: []
---

## Problem

Grounding language to robot observations using VLMs is useful for object goals but remains disjoint from the mapping process, lacking spatial precision. Specifying complex spatial goals ("between the sofa and TV") requires both language understanding and metric spatial reasoning.

## Key idea

VLMaps: a spatial map representation that directly fuses pretrained visual-language features (from CLIP/LSeg) with a 3D reconstruction of the physical world. Enables natural language indexing of the map without additional labeled data. Combined with LLMs, allows translating language commands into spatially precise navigation goals.

## Method

Build VLMaps by fusing visual-language feature embeddings from a pre-trained VLM into a 3D point cloud / voxel map during robot exploration. At query time, language prompts index the map via feature similarity to localize goals. LLMs decompose complex instructions into sequences of open-vocabulary navigation goals. Multiple robots with different embodiments can share VLMaps to generate obstacle maps on-the-fly.

## Results

Enables navigation according to more complex language instructions than existing methods, including spatial instructions ("three meters to the right of the chair"). Demonstrated in simulation and real-world environments.

## Limitations

Fused map quality depends on 3D reconstruction accuracy. Feature drift over large environments. Spatial reasoning limited by quality of LLM decomposition.

## Open questions

- How does VLMaps handle dynamic scenes where objects move?
- Can VLMaps be extended to encode temporal information?

## My take

A seminal work that directly fuses language features into spatial maps — a clean and influential approach. The multi-robot map sharing is an underappreciated contribution. This is one of the most cited works in open-vocabulary robot navigation.

## Related

- [[vision-language-navigation]]
- [[open-vocabulary-perception]]
- [[scene-graph]]
