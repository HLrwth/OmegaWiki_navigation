---
title: "MemoNav: Working Memory Model for Visual Navigation"
slug: "memonav-working-memory-model-visual-navigation"
arxiv: "2402.19161"
venue: "CVPR"
year: 2024
tags: [visual-navigation, memory, topological-map, graph-attention, image-goal-navigation]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "d04b78eaa37e31023f931eb737ada261c13815c3"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 16
keywords: [working memory, short-term memory, long-term memory, topological map, graph attention, image-goal navigation]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Existing image-goal navigation methods use all historical observations for decision-making without considering goal-relevant fractions, leading to inefficient exploration and poor long-horizon performance.

## Key idea

MemoNav: a working memory-inspired pipeline with three complementary memory types. Short-term memory (STM) stores dynamic map node features. A forgetting module retains informative STM fractions. Long-term memory (LTM) learns global scene representations by progressively aggregating STM. A graph attention module encodes STM + LTM to generate working memory (WM) with goal-relevant scene features.

## Method

Topological map as the base representation. STM: dynamically updated node features on the map. Forgetting module: prunes low-relevance STM entries to increase efficiency. LTM: progressive aggregation of STM features for global context. Graph attention module: combines STM + LTM into working memory for navigation decisions.

## Results

Significantly outperforms previous methods across all difficulty levels on multi-goal tasks in both Gibson and Matterport3D scenes. Qualitative results show more efficient, goal-relevant exploration paths.

## Limitations

Requires topological map construction. Forgetting module may discard useful information if goal-relevance signal is noisy. Performance depends on quality of the initial scene representation.

## Open questions

- How does the forgetting threshold affect performance across different scene complexities?
- Can the three-tier memory system be applied to object-goal navigation?

## My take

A cognitively well-grounded approach. The three-tier memory (STM/LTM/WM) mirrors human memory systems and provides both theoretical motivation and practical performance gains. The forgetting module is an underused idea in embodied AI.

## Related

- [[scene-graph-memory]]
- [[topological-map]]
- [[vision-language-navigation]]
