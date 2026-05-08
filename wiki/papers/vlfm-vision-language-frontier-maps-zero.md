---
title: "VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation"
slug: "vlfm-vision-language-frontier-maps-zero"
arxiv: "2312.03275"
venue: "ICRA"
year: 2024
tags: [zero-shot, objectnav, frontier-exploration, vision-language-model, semantic-navigation, frontier-map]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: "996fd7229e4aba2c9c33a6f2861e8020b8a2702e"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 284
keywords: [VLFM, frontier map, VLM, zero-shot objectnav, language-grounded value map, occupancy map, Boston Dynamics Spot]
domain: Robotics
code_url: "https://naoki.io/vlfm"
cited_by: []
---

## Problem

Semantic object-goal navigation in novel environments typically requires task-specific training or fine-tuning. Zero-shot methods are preferred for deployability but have lagged in performance.

## Key idea

VLFM: builds occupancy maps from depth observations to identify frontiers, then uses a pre-trained VLM to generate a language-grounded value map over those frontiers. The agent navigates to the highest-value frontier, selecting the most promising direction to explore for the target object — entirely zero-shot, no task-specific training.

## Method

Occupancy map from depth observations → frontier identification. RGB observations + pre-trained VLM → language-grounded value map per frontier. Greedy frontier selection based on value map. Evaluated on Gibson, HM3D, MP3D in Habitat simulator. Real-world deployment on Boston Dynamics Spot.

## Results

SOTA on all three ObjectNav datasets (Gibson, HM3D, MP3D) measured by SPL. Zero-shot with no task-specific training or pre-built maps. Successfully deployed on Spot in real office building environment.

## Limitations

Relies on VLM's semantic grounding quality. Depth-based occupancy maps may fail in complex 3D environments. Zero-shot does not leverage environment-specific data that could further improve performance.

## Open questions

- Can VLFM be extended to multi-step navigation with language instructions?
- How does it perform under dynamic object placement (objects moved between episodes)?

## My take

VLFM is an elegant zero-shot approach — the language-grounded frontier value map is simple and effective. SOTA on 3 ObjectNav benchmarks without training is impressive. Real-world Spot deployment adds practical credibility.

## Related

- [[open-vocabulary-perception]]
- [[topological-map]]

## Claims

- supports: [[zero-shot-vlm-generalizes-better-to-unseen-environments]]
