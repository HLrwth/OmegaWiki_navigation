---
title: "VLN-Game: Vision-Language Equilibrium Search for Zero-Shot Semantic Navigation"
slug: "vln-game-vision-language-equilibrium-search"
arxiv: ""
venue: "IEEE RA-L"
year: 2024
tags: [VLN, zero-shot, game-theory, object-goal-navigation, language-description, 3D-mapping]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "099ff9388e3d5a1d5bd552e7f41023a23e5ba5f5"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 13
keywords: [VLN-Game, game-theoretic, zero-shot, semantic navigation, 3D object map, equilibrium search, HM3D]
domain: Robotics
code_url: "https://sites.google.com/view/vln-game"
cited_by: []
---

## Problem

Object goal navigation methods focus on a single target modality (object name only), missing richer language descriptions with attributes and spatial relationships (e.g., "the black chair between the TV and desk"). Zero-shot handling of descriptive language targets is needed.

## Key idea

VLN-Game: a zero-shot framework for visual target navigation that processes both object names and descriptive language targets. Constructs a 3D object-centric spatial map (VLM features fused to 3D). Uses game-theoretic equilibrium search to match language descriptions (including attributes and spatial relations) to target candidates.

## Method

3D object-centric map: integrates pre-trained VLM features with 3D reconstruction for each detected object. Exploration: identifies promising candidate regions from the map. Game-theoretic VLM: two-player equilibrium game between language description and visual candidate to determine the best match. Evaluated on HM3D for ObjectNav and language-based navigation.

## Results

SOTA on HM3D ObjectNav and language-based navigation tasks (zero-shot). Real-world robot deployment demonstrated.

## Limitations

Requires 3D reconstruction of the environment — mapping overhead. Game-theoretic search may be slow for large candidate sets.

## Open questions

- Can game-theoretic equilibrium search be replaced by a more efficient inference procedure?
- How does VLN-Game handle novel attribute types not seen during VLM pretraining?

## My take

A novel use of game-theoretic reasoning for VLM-guided navigation. The equilibrium search formulation for descriptor matching is creative, though potentially expensive.

## Related

- [[scene-graph]]
- [[open-vocabulary-perception]]
- [[vision-language-navigation]]

## Claims

- supports: [[game-theoretic-vlm-outperforms-single-modality-objectnav]]
