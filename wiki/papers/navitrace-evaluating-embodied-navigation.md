---
title: "NaviTrace: Evaluating Embodied Navigation of Vision-Language Models"
slug: navitrace-evaluating-embodied-navigation
arxiv: ""
venue: "ICRA"
year: 2025
tags: [VLM, navigation, benchmark, evaluation, embodied-ai, spatial-reasoning, robotics]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "e18ea737a9ff7b39e200d58702370e33ac171736"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 9
keywords: [NaviTrace, VQA benchmark, navigation trace, semantic-aware trace score, DTW, embodiment-conditioned, VLM evaluation]
domain: Robotics
code_url: "https://leggedrobotics.github.io/navitrace_webpage/"
cited_by: []
---

## Problem

Evaluating VLMs' actual navigation capabilities is hindered by costly real-world trials, overly simplified simulations, and limited benchmarks. There is no standardized way to measure whether VLMs can reason about embodied navigation paths in realistic scenes, accounting for embodiment type (legged robot vs. wheeled vs. human).

## Key idea

NaviTrace: a Visual Question Answering benchmark where a VLM receives a navigation instruction and embodiment type, then must output a **2D navigation trace in image space**. Evaluation uses a **semantic-aware trace score** combining Dynamic Time Warping (DTW) distance, goal endpoint error, and embodiment-conditioned penalties from per-pixel semantics.

## Method

1. **Benchmark Construction**: 1000 scenarios with 3000+ expert traces across diverse real-world navigation settings.
2. **Task**: Given image + instruction + embodiment type → predict 2D path trace in image coordinates.
3. **Semantic-Aware Trace Score**: Combines DTW (path shape similarity), goal endpoint error, and embodiment-specific penalties (e.g., wheeled robot cannot traverse stairs).
4. **Evaluation**: 8 state-of-the-art VLMs evaluated; metric correlates with human preference judgments.

## Results

- Consistent gap between VLMs and human expert performance (best VLM: ~34.55 vs. human: ~75.04)
- Key failure modes: poor spatial grounding and goal localization
- Provides leaderboard for systematic comparison of VLM navigation capability

## Limitations

- 2D trace in image space is a proxy for actual 3D navigation; may not capture all real-world challenges
- Benchmark is static (image-based); does not capture sequential decision-making during navigation
- Embodiment penalties are heuristic-based

## Open questions

- How to improve VLM spatial grounding for navigation?
- Can VLMs trained specifically on navigation traces close the gap with human experts?

## My take

Useful benchmark contribution for the VLM-for-navigation research community. The embodiment-conditioned metric is a nice innovation. The results showing a large gap between VLM and human performance (34 vs 75) highlight that current VLMs lack reliable spatial grounding for navigation, which is an important finding for the field.

## Related

- [[vision-language-navigation]] — primary evaluation domain
- [[zero-shot-navigation]] — related topic
