---
title: "Vision-Language Navigation"
tags: [embodied-ai, navigation, NLP, CV, robotics]
my_involvement: main-focus
sota_updated: 2026-04-25
key_venues: [CVPR, ICCV, NeurIPS, ICLR, CoRL, IROS, ECCV]
related_topics:
  - scene-graph-memory
  - object-goal-navigation
  - zero-shot-navigation
  - large-language-model-navigation
key_people: []
---

## Overview

Vision-language navigation (VLN) tasks an embodied agent with reaching a goal location by following natural language instructions in a previously unseen 3D environment. Core challenges include cross-modal grounding (aligning words to visual regions), long-horizon planning, and generalization to novel environments and instructions. Key benchmarks are R2R (Room-to-Room), REVERIE, SOON, and RxR.

Modern approaches span three paradigms: (1) supervised encoder-decoder agents trained on path-instruction pairs, (2) map-based agents that maintain topological or metric maps, and (3) zero-shot agents that elicit navigation behavior from pre-trained VLMs or LLMs without task-specific fine-tuning.

## Timeline

- **2018–2020**: Seq2Seq and attention-based VLN agents; R2R benchmark
- **2020–2022**: Graph-based waypoint selection; object-goal navigation; foundation model zero-shot probing
- **2022–2023**: Transformer-based agents (HAMT, DUET, MTVM); LLM-augmented planning (LM-Nav, NavGPT)
- **2023–2025**: Open-vocabulary 3D scene graphs; VLM-native navigation; GNM/ViNT foundation navigation models
- **2025–2026**: VLA models (OmniVLA, AsyncVLA); scene graph retrieval-augmented navigation; multi-robot VLN

## Seminal works

- Room-to-Room (Anderson et al., 2018) — established the VLN benchmark
- HAMT (Chen et al., 2023) — history-aware multimodal transformer
- DUET (Chen et al., 2022) — dual-scale graph transformer
- NavGPT (Zhou et al., 2023) — explicit LLM reasoning for VLN
- ConceptGraphs (Gu et al., 2023) — open-vocabulary 3D scene graphs

## SOTA tracker

See ingested papers for current benchmark numbers on R2R, REVERIE, and object-goal navigation tasks.

### Recent work

- (2022) [[multimodal-transformer-variable-length-memory-vision]] — variable-length memory bank for VLN; +2% SR on R2R (ECCV 2022)
- (2024) [[mc-gpt-empowering-vision-language-navigation]] — topological map + NCoT for interpretable LLM-based VLN on REVERIE and R2R

## Open problems

- Persistent long-term memory for multi-room and multi-step navigation
- Closed-loop error recovery during execution
- Instruction ambiguity resolution
- Transfer from simulation to real robots

## My position

Scene graphs as a queryable, structured long-term memory are a promising direction that combines the interpretability of explicit maps with the semantic richness of language-grounded representations.

## Research gaps

- Scene graph construction that is fast enough for real-time navigation
- Efficient graph querying under partial observability
- Bridging instruction-conditioned navigation and manipulation through shared scene graph memory

## Key people
