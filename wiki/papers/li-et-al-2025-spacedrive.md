---
title: "SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving"
slug: "li-et-al-2025-spacedrive"
arxiv: "2512.10719"
venue: "CVPR"
year: 2025
tags: [autonomous-driving, spatial-reasoning, vlm, 3d-positional-encoding, trajectory-planning, end-to-end]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: ["SpaceDrive", "3D positional encoding", "VLM", "autonomous driving", "nuScenes", "Bench2Drive", "trajectory regression"]
domain: CV
code_url: ""
cited_by: []
---

## Problem

VLMs struggle with 3D spatial reasoning required for autonomous driving due to (1) lack of 3D pre-training and (2) digit-by-digit numerical token processing that treats coordinates as text rather than continuous spatial quantities.

## Key idea

SpaceDrive replaces textual digit tokens with explicit 3D positional encodings (PEs) derived from multi-view depth estimation, historical ego-states, and text prompts, enabling joint semantic-spatial reasoning and direct trajectory coordinate regression.

## Method

A universal 3D PE encoder maps all coordinates (from depth, ego-states, waypoints) to the same embedding space. These PEs augment corresponding 2D visual tokens and replace digit-wise token generation for outputs. A regression-based decoder with regression loss replaces classification-based trajectory prediction.

## Results

State-of-the-art open-loop performance on nuScenes among VLM-based methods. Driving Score of 78.02 (2nd-best VLM-based planner) on Bench2Drive closed-loop benchmark.

## Limitations

Requires accurate depth estimation for 3D PE generation. 2nd-best (not 1st) on closed-loop suggests room for improvement. Only evaluated on driving benchmarks.

## Open questions

Can 3D PE encoding improve VLMs for robot navigation in unstructured indoor environments? How does the approach handle dynamic objects?

## My take

Clean insight: treat spatial coordinates as positional encodings rather than text tokens. The regression-based decoder is the right inductive bias. Good reference for spatial VLM work in navigation and driving.

## Related

- [[open-vocabulary-perception]] (concept)
