---
title: "Object-Goal Navigation"
tags: [embodied-ai, navigation, object-finding, CV, robotics]
my_involvement: reading
sota_updated: 2026-05-02
key_venues: [CVPR, ICCV, CoRL, IROS, NeurIPS]
related_topics:
  - vision-language-navigation
  - scene-graph-memory
  - zero-shot-navigation
key_concepts:
  - open-vocabulary-perception
  - scene-graph
  - topological-map
---

## Overview

Object-goal navigation (ObjectNav) tasks an agent with **finding an instance of a target object category** (e.g., "find a chair") in an unknown environment without a pre-built map. The agent must explore efficiently, recognize the target object, and stop when it is within a threshold distance.

ObjectNav is closely related to VLN but simpler in the instruction dimension (a single object category vs. multi-step natural language). It is harder in the exploration dimension — the environment layout is unknown and must be discovered through active exploration.

**Primary benchmarks**: AI2-THOR, HM3D (Habitat), Gibson; evaluated by success rate (SR) and success weighted by path length (SPL).

## Core Approaches

### Modular Systems (Exploration + Object Detection)
Separate the problem into exploration (building a semantic map) and object recognition (detecting the target). PONI computes potential functions over a semantic map to guide exploration toward likely target locations. Goal-Oriented Semantic Exploration (Chaplot et al., 2020) learns a semantic policy that extends classical exploration with object-category priors.

### End-to-End Learned Policies
Train a policy directly from image observations to actions. These are sample-efficient in simulation but generalize poorly. CogNav (2024) adds a finite-state machine driven by LLM reasoning over predicted scene structure to improve interpretability and success on complex multi-room navigation.

### Zero-Shot VLM-Based Agents
Use CLIP, GPT, or SAM to score semantic frontiers and navigate without task-specific training. CoWs, ESC, and VLFM are strong zero-shot baselines. VLFM (Yokoyama et al., 2023) uses a VLM to assign semantic scores to unexplored frontiers, effectively creating a "language-conditioned exploration policy" without any ObjectNav-specific training.

### Scene Graph + LLM Agents
Build an online 3D scene graph and use an LLM to reason about likely object locations. SG-Nav (2024) constructs an online scene graph on-the-fly and prompts GPT-4 with the serialized graph to decide which region to explore next. This achieves strong zero-shot ObjectNav performance by combining object-level memory with LLM commonsense.

## Timeline

| Period | Development |
|--------|-------------|
| **2019–2021** | Goal-Oriented Semantic Exploration (Chaplot et al.); PONI potential functions |
| **2022–2023** | CoWs on Pasture: CLIP zero-shot ObjectNav; ESC: soft commonsense constraints |
| **2023–2024** | VLFM: VLM-scored frontiers; SG-Nav: online SG + LLM; CogNav: cognitive FSM |
| **2024–2026** | Memory-over-maps: keyframe memory without 3D reconstruction; multi-goal and language-conditioned variants |

## Seminal Works in This Corpus

| Paper | Contribution |
|-------|-------------|
| [[object-goal-navigation-using-goal-oriented]] | Goal-oriented semantic exploration; modular baseline |
| [[cows-pasture-baselines-benchmarks-language-driven]] | CoWs: CLIP + frontier exploration; comprehensive zero-shot baselines |
| [[esc-exploration-soft-commonsense-constraints-zero]] | ESC: commonsense priors for exploration without map building |
| [[sg-nav-online-3d-scene-graph]] | Online SG + GPT-4 for zero-shot ObjectNav |
| [[cognav-cognitive-process-modeling-object-goal]] | LLM-driven cognitive FSM for multi-room ObjectNav |
| [[vint-foundation-model-visual-navigation]] | ViNT: visual goal-conditioned policy applicable to ObjectNav |

## Relationship to VLN and Scene Graph Research

ObjectNav is a stepping stone toward full VLN:
- **Simpler instruction** (one object category vs. complex language), which makes it ideal for evaluating the scene graph memory and exploration components in isolation
- **Exploration behavior** is the hardest shared challenge — both ObjectNav and VLN require intelligent, non-random exploration
- Scene graph memory is especially powerful here: the agent can reason "I have explored two bedrooms and a kitchen; a bathroom probably has a toilet" using the spatial memory built so far

For your research on closed-loop FM↔SG reasoning, ObjectNav is a natural **first testbed** — simpler than full VLN but still exercises the core components of scene graph memory and foundation model integration.
