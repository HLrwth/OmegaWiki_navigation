---
title: "Omnidirectional DSG Reasoning"
aliases: ["omnidirectional dynamic scene graph reasoning", "3D octant DSG prompting", "token-efficient DSG navigation"]
tags: [scene-graph, LLM, omnidirectional-perception, navigation]
maturity: emerging
key_papers:
  - omnivln-omnidirectional-3d-perception
date_updated: 2026-05-06
related_concepts:
  - scene-graph
  - open-vocabulary-perception
  - uav-vln
---

## Definition

Omnidirectional DSG reasoning combines broad 360-degree 3D perception with hierarchical dynamic scene graphs and compact egocentric prompts for LLM navigation.

## Why it matters

More perception can create more tokens and more reasoning confusion. The key is to preserve local detail while summarizing distant rooms and object groups.

[[omnivln-omnidirectional-3d-perception]] does this with rotating LiDAR, panoramic vision, a five-layer DSG, and an agent-centric 3D octant prompt interface.

## Open questions

Dynamic people, online graph updates at control rate, and fully onboard reasoning remain hard. The representation is promising, but the system stack is still heavy.
