---
title: "Topological Map"
aliases: ["waypoint graph", "navigation graph", "topological graph"]
tags: [navigation, map, embodied-ai, graph, waypoint]
maturity: stable
key_papers:
  - semi-parametric-topological-memory-navigation
  - ving-learning-open-world-navigation-visual
  - rapid-exploration-open-world-navigation-latent
  - viking-vision-based-kilometer-scale-navigation
  - chen-et-al-2024-mapgpt
  - vint-foundation-model-visual-navigation
  - gnm-general-navigation-model-drive-any
  - lm-nav-robotic-navigation-large-pre
  - think-global-act-local-dual-scale
  - sysnav-multi-level-cooperation
  - robohop-topological-navigation
first_introduced: "Kuipers (1978) — cognitive map theory; adapted for robot navigation in 1990s"
date_updated: 2026-05-04
related_concepts:
  - scene-graph
  - open-vocabulary-perception
---

## Definition

A topological map represents an environment as a graph where **nodes are locations** (rooms, junctions, or sampled visual keyframes) and **edges encode traversability / reachability** between adjacent locations. Unlike metric maps, topological maps do not require precise coordinate systems — connectivity and relative ordering are sufficient for navigation.

Formally: G = (N, E) where N = {n_i} are place nodes and E = {(n_i, n_j)} are traversable edges, typically annotated with distance, direction, or the visual observation captured at that edge.

**Key idea**: store *connectivity, not coordinates*. The agent does not know that location A is "3.2 meters northeast of B" — only that A and B are *directly reachable* from each other. This omission is a feature: it makes the representation robust to odometry drift and cheap to plan over.

## Distinction from Scene Graphs and Metric Maps

| Representation | Stores | Strength | Weakness |
|---------------|--------|----------|----------|
| **Metric map** (occupancy grid, SDF) | exact (x, y, z) of every cell | precise obstacle avoidance | expensive, drifts with odometry, brittle |
| **Topological map** | which places connect to which | compact, robust to drift, fast graph-search planning | no fine-grained geometry |
| **Scene graph** | objects + semantic relations | language-queryable, supports LLM reasoning | does not directly support routing |

These are complementary: many strong systems combine a topological backbone (for routing) with a scene graph layer (for semantic reasoning) and a local metric layer (for obstacle avoidance).

## Why It Dominates VLN Literature

1. **Planning is cheap.** Dijkstra / A* on a sparse graph beats searching over a dense voxel grid by orders of magnitude.
2. **Built online from observations.** Every keyframe the robot captures becomes a node; edges come from "I walked from here to there" or from a learned reachability network predicting "these two views look reachable" (the SPTM paradigm).
3. **Robust to noisy odometry.** Connectivity survives sensor drift — metric coordinates do not. This is why outdoor and large-scale indoor systems prefer topological backbones.
4. **Composes with language.** Recent work (LM-Nav, MapGPT) feeds the graph to an LLM as text — "you have visited rooms A, B, C; A↔B and B↔C are connected" — and the LLM plans linguistically over it.

## Role in Modern VLN Systems

Topological maps appear in VLN in two distinct ways:

**As waypoint graphs** (e.g., R2R benchmark): navigation graphs are pre-built; the agent selects the next node to move to at each step. HAMT and DUET encode the full graph history using transformers.

**As online-built navigation graphs** (e.g., SPTM, LM-Nav, MapGPT, GNM): the agent constructs a sparse graph of visited/observed locations on-the-fly. Nodes are keyframes; edges are inferred from visual similarity, learned reachability, or actual traversal. The LLM or foundation model then plans paths over this graph.

## Lineage in This Wiki

| Year | Paper | Contribution |
|------|-------|-------------|
| 2018 | [[semi-parametric-topological-memory-navigation]] | SPTM: original semi-parametric topological memory; learned reachability network builds the graph from random-walk footage |
| 2021 | [[ving-learning-open-world-navigation-visual]] | ViNG: first real-outdoor topological-graph navigator from offline data; introduces negative mining and graph pruning that make SPTM-style approaches work in the wild |
| 2021 | [[rapid-exploration-open-world-navigation-latent]] | RECON: VIB latent goal model + topological graph for open-world outdoor exploration; introduces uninformed physical search and image-based localization (AssociateToVertex) |
| 2022 | [[viking-vision-based-kilometer-scale-navigation]] | ViKiNG: introduces ViKiNG-A* — physical A* search with geographic-hint heuristic (satellite/roadmap/GPS); km-scale navigation; the framework ViNT Section 4 inherits |
| 2022 | [[lm-nav-robotic-navigation-large-pre]] | LM-Nav: adds CLIP + LLM on top of an SPTM-style graph for language-goal navigation |
| 2022 | [[think-global-act-local-dual-scale]] | DUET: dual-scale graph transformer over R2R waypoint graphs |
| 2023 | [[gnm-general-navigation-model-drive-any]] | GNM: first cross-embodiment navigation foundation model trained on diverse robot data |
| 2023 | [[vint-foundation-model-visual-navigation]] | ViNT: direct follow-up to GNM; same lab, benchmarks against and improves over GNM on cross-embodiment visual navigation |
| 2024 | [[chen-et-al-2024-mapgpt]] | MapGPT: feeds the online topological map to GPT-4 as text |

## LLM-Augmented Topological Planning

MapGPT (Chen et al., 2024) shows that providing GPT-4 with a structured online topological map significantly improves zero-shot VLN — the model can reason about "I have already visited the bedroom, the kitchen is likely connected via the hallway" using the map as grounding. This is the topological analog of scene graph prompting.

## 2026 Landscape: Pure vs. Hybrid

The cleaner cut than "topological vs. scene graph" is which papers commit to one layer vs. both. The hybrid bucket is the fastest-growing in 2025–2026.

| Pure topological | Pure scene graph | Hybrid (both layers) |
|------------------|------------------|----------------------|
| [[vint-foundation-model-visual-navigation]], [[gnm-general-navigation-model-drive-any]], [[embodied-navigation-foundation-model]] (foundation-model navigation) | [[conceptgraphs-open-vocabulary-3d-scene-graphs]], [[sayplan-grounding-large-language-models-using]], [[sg-nav-online-3d-scene-graph]] (LLM planning over SGs) | [[hierarchical-open-vocabulary-3d-scene-graphs]], [[fsr-vln-fast-slow-reasoning-vision]], [[robohop-topological-navigation]], [[chen-et-al-2024-mapgpt]], [[sysnav-multi-level-cooperation]] |

Pure-topological systems dominate real-robot deployment and cross-embodiment work. Pure scene-graph systems dominate LLM-driven object-centric tasks. Hybrid systems use the topological layer for routing and the scene graph for "what is at each node" — and exploit inconsistency between them as a failure-detection signal.

[[robohop-topological-navigation]] adds a finer-grained variant: the graph is still topological, but nodes are open-vocabulary image segments rather than whole images or metric 3D objects.

## Relationship to Closed-Loop FM ↔ SG Research

Topological maps are the *navigation routing layer*; scene graphs are the *semantic reasoning layer*. Closed-loop reasoning benefits from both:
- Use the topological map to plan multi-hop routes and track visited locations
- Use the scene graph to answer "what is at location n_i?" and reason about object identity
- Inconsistency between the topological plan and observed scene graph state is a strong failure signal
