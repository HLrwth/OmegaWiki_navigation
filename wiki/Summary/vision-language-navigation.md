---
title: "Vision-Language Navigation"
scope: "Embodied AI — navigating environments using natural language instructions and visual observations, with structured memory representations"
key_topics:
  - vision-language-navigation
  - scene-graph-memory
  - object-goal-navigation
  - zero-shot-navigation
paper_count: 68
date_updated: 2026-04-25
---

## Overview

Vision-language navigation (VLN) is the problem of directing an embodied agent through a physical environment using natural language instructions. The agent must align rich language semantics with real-time visual observations to plan and execute navigation trajectories. This wiki tracks the intersection of VLN with structured memory, particularly scene graphs as long-term spatial and semantic memory.

## Core areas

- [[vision-language-navigation]] — core task formulation, benchmarks (R2R, REVERIE, ScanQA), and instruction-following agents
- [[scene-graph-memory]] — 3D and topological scene graphs as structured environment representations for navigation memory
- [[object-goal-navigation]] — finding specific objects in unseen environments; closely related to VLN when guided by language
- [[zero-shot-navigation]] — using foundation models (LLMs, VLMs, CLIP) without task-specific training
- [[large-language-model-navigation]] — LLMs as planners, reasoners, and waypoint generators for navigation agents

## Evolution

Early VLN relied on recurrent attention over panoramic views. Transformers with history-aware encoding (HAMT, DUET) improved instruction grounding. The shift toward zero-shot and foundation-model approaches (NavGPT, MapGPT, VLM-Nav) reduced reliance on task-specific supervision. Concurrently, explicit 3D scene graph representations emerged as persistent memory alternatives to learned latent states, with ConceptGraphs, SG-Nav, and SayPlan demonstrating LLM-grounded planning over open-vocabulary scene graphs.

## Current frontiers

- Scene graphs as queryable long-term memory during navigation
- Online and incremental scene graph construction from streaming observations
- Integration of retrieval-augmented generation with 3D scene graphs
- Multi-robot cooperative navigation with shared semantic maps
- VLA (vision-language-action) models for unified navigation and manipulation

## Key references

See paper index for full list. Landmark papers include [[sayplan-grounding-large-language-models-using-3d-scene-graphs]], [[sg-nav-online-3d-scene-graph-prompting]], [[conceptgraphs-open-vocabulary-3d-scene-graphs]], [[navgpt-explicit-reasoning-in-vision-and-language-navigation]], [[history-aware-multimodal-transformer-for-vision-and-language-navigation]].

## Related

- [[vision-language-navigation]]
- [[scene-graph-memory]]
