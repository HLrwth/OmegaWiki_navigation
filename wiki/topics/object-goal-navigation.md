---
title: "Object-Goal Navigation"
tags: [embodied-ai, navigation, object-finding, CV, robotics]
my_involvement: reading
sota_updated: 2026-04-25
key_venues: [CVPR, ICCV, CoRL, IROS]
related_topics:
  - vision-language-navigation
  - scene-graph-memory
  - zero-shot-navigation
key_people: []
---

## Overview

Object-goal navigation (ObjectNav) tasks an agent with finding an object of a given category (e.g., "find a chair") in an unknown environment without a map. Evaluation is on AI2-THOR, HM3D, and Gibson benchmarks. Approaches range from modular systems (exploration + object detection) to end-to-end learned policies and zero-shot VLM-based agents.

## Timeline

- **2019–2021**: Modular exploration + semantic segmentation baselines (PONI, Goal-Oriented Semantic Exploration)
- **2022–2023**: Foundation-model zero-shot agents (CoWs, ESC, VLFM); LLM commonsense for navigation
- **2024–2026**: Scene graph and open-vocabulary map-based agents; multi-goal and language-conditioned variants

## Seminal works

- Chaplot et al. (2020) — Goal-Oriented Semantic Exploration
- Ramakrishnan et al. (2022) — PONI potential functions
- Gadre et al. (2022) — CoWs on Pasture (CLIP zero-shot)
- Yokoyama et al. (2023) — VLFM (vision-language frontier maps)
- Zhou et al. (2023) — ESC with soft commonsense constraints

## SOTA tracker

Current top methods on HM3D ObjectNav use frontier-based exploration guided by VLM semantic predictions, or explicit scene graph memory with LLM querying.

## Open problems

- Multi-object and relational goal navigation
- Navigation in dynamic environments
- Sample-efficient learning for new object categories

## My position

ObjectNav is a natural evaluation setting for scene-graph memory: agents that maintain a semantic map can answer object-goal queries without revisiting rooms.

## Research gaps

- Structured long-term memory (scene graphs) as explicit ObjectNav policy components
- Language-compositional object goals ("the mug next to the laptop")

## Key people
