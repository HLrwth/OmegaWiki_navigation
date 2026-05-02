---
title: "Zero-Shot Navigation with Foundation Models"
tags: [zero-shot, foundation-models, VLM, LLM, navigation, embodied-ai]
my_involvement: reading
sota_updated: 2026-04-25
key_venues: [CVPR, NeurIPS, ICLR, CoRL]
related_topics:
  - vision-language-navigation
  - object-goal-navigation
  - large-language-model-navigation
key_people: []
---

## Overview

Zero-shot navigation leverages pre-trained foundation models (CLIP, GPT-4, LLaVA, etc.) to navigate without task-specific training. Agents use VLMs for semantic frontier scoring, LLMs for high-level planning and commonsense reasoning, or both in modular pipelines.

## Timeline

- **2022**: CLIP-Nav, CoWs — CLIP-based zero-shot probing for VLN and ObjectNav
- **2023**: VLFM, ESC, NavGPT, LM-Nav — LLM/VLM modular navigation pipelines
- **2024–2025**: VLN-Game, MapGPT, GC-VLN — LLM-as-planner with map grounding
- **2026**: VLN-Game equilibrium search, neuro-symbolic reasoning (VL-Nav)

## Seminal works

- CLIP-Nav (Dorbala et al., 2022)
- LM-Nav (Shah et al., 2022)
- NavGPT (Zhou et al., 2023)
- VLFM (Yokoyama et al., 2023)
- MapGPT (Chen et al., 2024)
- SayCan [[say-grounding-language-robotic-affordances]] (Ahn et al., 2022) — affordance-grounded LLM planning for long-horizon robot tasks

## SOTA tracker

Zero-shot agents approach supervised baselines on R2R; on ObjectNav, frontier-VLM methods are competitive with trained agents.

## Open problems

- Hallucination and error propagation in LLM-based navigation plans
- Closed-loop re-planning on observation mismatch
- Grounding language plans to metric waypoints

## My position

Zero-shot navigation demonstrates the power of foundation models but lacks persistent structured memory; scene graphs are a natural complement.

## Research gaps

- Combining zero-shot VLM reasoning with structured (scene graph) memory
- Efficient online replanning with structured world state

## Key people
