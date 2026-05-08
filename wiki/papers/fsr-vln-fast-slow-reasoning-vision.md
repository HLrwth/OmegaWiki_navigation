---
title: "FSR-VLN: Fast and Slow Reasoning for Vision-Language Navigation with Hierarchical Multi-modal Scene Graph"
slug: "fsr-vln-fast-slow-reasoning-vision"
arxiv: "2509.13733"
venue: "IROS"
year: 2025
tags: [VLN, scene-graph, fast-slow-reasoning, humanoid-robot, hierarchical, multi-modal]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "c1c7f3eb815c3ed026baa11a188cc5e5fb41c9cd"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 11
keywords: [FSR-VLN, fast-slow reasoning, HMSG, hierarchical scene graph, humanoid robot, VLN, UNITREE-G1]
domain: Robotics
code_url: "https://horizonrobotics.github.io/robot_lab/fsr-vln/"
cited_by: []
---

## Problem

Existing VLN approaches have low success rates in long-range navigation and high inference latency, especially when using VLMs for every decision step. Hierarchical spatial reasoning and compute efficiency are both needed.

## Key idea

FSR-VLN: combines a Hierarchical Multi-modal Scene Graph (HMSG) with Fast-to-Slow Navigation Reasoning (FSR). The HMSG supports progressive retrieval from room-level to object-level. FSR first applies fast matching (feature similarity) to select candidate rooms/views/objects; only falls back to slow VLM reasoning for final goal selection when fast intuition is insufficient. Deployed on a Unitree-G1 humanoid robot.

## Method

HMSG: hierarchical graph with room nodes → view nodes → object nodes, each with multi-modal features (visual + semantic). Fast matching: cosine similarity over HMSG features to shortlist candidates. Slow reasoning: VLM prompt with shortlisted candidates for final goal selection. Integration: speech interaction, LLM planning, and robot control on humanoid. Evaluated on 4 indoor datasets with 87 diverse instructions.

## Results

SOTA retrieval success rate (RSR) across all 4 datasets. 82% reduction in response time vs. VLM-only methods (by only activating slow reasoning when fast fails). Real-world humanoid navigation with speech interaction.

## Limitations

HMSG construction requires RGBD + pose data. Performance depends on quality of fast matching features. Evaluation with only 87 instructions — limited diversity.

## Open questions

- How does the fast-slow threshold affect the quality-latency tradeoff?
- Can HMSG be constructed incrementally without pose sensors?

## My take

A practical fast-slow reasoning design for VLN that achieves significant latency reduction without sacrificing accuracy. The hierarchical scene graph as a progressive retrieval index is an elegant memory design for humanoid navigation.

## Related

- [[scene-graph]]
- [[topological-map]]
- [[vision-language-navigation]]

## Claims

- supports: [[hierarchical-scene-graph-enables-fast-slow-vln-reasoning]]
