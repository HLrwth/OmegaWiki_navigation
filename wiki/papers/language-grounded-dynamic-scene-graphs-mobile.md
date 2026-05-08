---
title: "Language-Grounded Dynamic Scene Graphs for Interactive Object Search with Mobile Manipulation"
slug: language-grounded-dynamic-scene-graphs-mobile
arxiv: "2403.08605"
venue: "IEEE RA-L"
year: 2024
tags: [scene-graph, mobile-manipulation, LLM, zero-shot, open-vocabulary, object-search, dynamic-scene-graph, embodied-ai]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "e0cbbf3460ca16d27269966fefcb9f4954cc293c"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 106
keywords: [language-grounded scene graph, dynamic scene graph, interactive object search, mobile manipulation, zero-shot, open-vocabulary]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Mobile manipulation robots need to autonomously execute long-horizon tasks in unexplored environments involving both navigation and manipulation. Existing methods focus on explored environments or separate navigation/manipulation. A zero-shot, open-vocabulary approach that handles large unexplored environments and integrates both modalities is needed.

## Key idea

Ground language models within **structured open-vocabulary scene graphs** that are dynamically updated as the environment is explored. Tightly interleave the scene graph with an **object-centric action space**. The approach is zero-shot, open-vocabulary, and extensible to diverse mobile manipulation and household tasks.

## Method

1. **Open-Vocabulary Scene Graph**: Build dynamic scene graph from object detections with open-vocabulary features; update as environment is explored.
2. **LLM Grounding**: Ground LLM task decomposition and planning within scene graph structure.
3. **Object-Centric Action Space**: Actions defined over scene graph objects for tight integration.
4. **Semantic Interactive Search**: Demonstrate in a novel task requiring both navigation and manipulation.

## Results

- Substantially improved search efficiency vs. conventional baselines and SOTA approaches
- Effective on abstract tasks beyond direct object search
- Real-world and simulation validation in large realistic indoor environments

## Limitations

- Requires accurate object detection for scene graph construction
- LLM inference overhead for each planning step
- Limited to structured indoor environments

## Open questions

- How does open-vocabulary scene graph quality affect downstream task success?
- Can this approach handle manipulation of articulated objects (drawers, doors)?

## My take

Strong integration of dynamic scene graphs with LLM-based planning for mobile manipulation. The zero-shot open-vocabulary property makes it practically useful for novel environments. The tight coupling between scene graph and action space is a good design choice for manipulation.

## Related

- [[scene-graph]] — dynamic open-vocabulary scene graph for exploration and planning
- [[scene-graph-memory]] — closely related research direction
- [[hierarchical-open-vocabulary-3d-scene-graphs]] — related hierarchical open-vocab 3DSG work
