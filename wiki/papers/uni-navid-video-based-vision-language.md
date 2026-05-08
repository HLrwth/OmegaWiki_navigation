---
title: "Uni-NaVid: A Video-based Vision-Language-Action Model for Unifying Embodied Navigation Tasks"
slug: "uni-navid-video-based-vision-language"
arxiv: ""
venue: "IEEE T-ITS"
year: 2025
tags: [VLA, embodied-navigation, video-input, multi-task, end-to-end, online-token-merge]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "532b2c9cce4bb707be5595d2e2df8828889b572d"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 113
keywords: [Uni-NaVid, VLA, embodied navigation, multi-task, video, token merge, VLN, ObjectNav, EQA, human-following]
domain: Robotics
code_url: "https://pku-epic.github.io/Uni-NaVid"
cited_by: []
---

## Problem

Most navigation agents are specialized for a single task (VLN, ObjectNav, EQA, or person following), missing synergies between tasks and requiring separate models. Multi-task embodied navigation with a single unified model is challenging due to diverse input modalities and action spaces.

## Key idea

Uni-NaVid: a video-based vision-language-action (VLA) model that unifies VLN, ObjectNav, EQA, and human-following under a single model. Takes natural language + RGB video as input; outputs low-level robot actions end-to-end. An online token merge strategy consolidates similar visual tokens spatially and temporally for efficient 5 Hz inference.

## Method

Architecture: VLA model with video input, online token merge (spatiotemporal deduplication of similar visual tokens). Trained on 3.6M navigation samples across all four task types. Token merge: merges tokens with high cosine similarity across frames and spatial neighbors, reducing sequence length for efficient inference. End-to-end: directly outputs discrete actions (Forward, Left, Right, Stop).

## Results

State-of-the-art performance across diverse navigation benchmarks. 5 Hz inference speed via token merge. Multi-task training synergies: training on all tasks improves individual task performance.

## Limitations

Requires 3.6M training samples — substantial data collection effort. End-to-end VLA may struggle with compositional novel instructions. Real-world deployment limited to environments similar to training distribution.

## Open questions

- How much of the benefit comes from multi-task training vs. model scale?
- Does Uni-NaVid handle zero-shot generalization to novel instruction types?

## My take

An important step towards unified embodied navigation models. The online token merge strategy addresses a practical efficiency bottleneck for video-input VLAs. The multi-task synergy finding is encouraging for the field.

## Related

- [[vision-language-navigation]]
- [[open-vocabulary-perception]]

## Claims

- supports: [[multi-task-vla-synergies-improve-individual-navigation-tasks]]
