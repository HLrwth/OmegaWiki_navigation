---
title: "Vision-Language Navigation"
tags: [embodied-ai, navigation, NLP, CV, robotics]
my_involvement: main-focus
sota_updated: 2026-05-02
key_venues: [CVPR, ICCV, NeurIPS, ICLR, CoRL, IROS, ECCV, RSS]
related_topics:
  - scene-graph-memory
  - object-goal-navigation
  - zero-shot-navigation
key_people: []
key_concepts:
  - scene-graph
  - topological-map
  - open-vocabulary-perception
  - navigation-world-model
---

## Overview

Vision-language navigation (VLN) tasks an embodied agent with reaching a goal by following natural language instructions in a 3D environment. The agent observes egocentric RGB(-D) images and must ground linguistic phrases (rooms, objects, spatial relations, actions) to visual observations across potentially many steps.

**Core challenges:**
- **Cross-modal grounding**: aligning "turn left at the couch" to the correct visual landmark at the right moment
- **Long-horizon memory**: recalling "the kitchen I passed two minutes ago" without revisiting
- **Environment generalization**: instructions and environments at test time differ from training
- **Partial observability**: the agent sees only its current viewpoint, not the full map

**Primary benchmarks**: R2R (Room-to-Room), REVERIE, SOON, RxR, ScanQA, MP3D-EQA, HM3D-ObjectNav

## Three Dominant Paradigms

### 1. Supervised Encoder-Decoder Agents
Train a policy end-to-end on path-instruction pairs. History encoded via recurrent networks (LSTM, transformer). HAMT and DUET are representative — they encode full navigation history as a graph and achieve strong R2R scores. Weakness: poor generalization to novel environments and instruction types.

### 2. Map-Based Agents
Maintain an explicit spatial representation — topological graph, semantic map, or 3D scene graph — that accumulates observations over time. The map decouples perception from planning and enables multi-hop reasoning. ConceptGraphs, HOV-SG, and SayPlan demonstrate LLM planning over 3D scene graphs. Strong generalization, but map construction adds latency.

### 3. Zero-Shot / Foundation Model Agents
Elicit navigation behavior from pre-trained VLMs or LLMs without task-specific fine-tuning. Agents like LM-Nav, NavGPT, VLFM, and CoWs achieve competitive results by composing foundation model capabilities at inference time. GNM and ViNT learn general navigation policies on diverse robot datasets and transfer zero-shot. These systems sacrifice some task-specific performance for broad generalizability.

## Field Timeline

| Period | Key developments |
|--------|-----------------|
| **2018–2020** | Seq2Seq VLN agents; R2R benchmark (Anderson et al., 2018); attention over instruction tokens |
| **2020–2022** | Graph-based waypoint selection (HAMT, DUET); object-goal navigation matures; CLIP for zero-shot probing |
| **2022–2023** | LLM-augmented planning (LM-Nav, NavGPT, SayPlan); GNM/ViNT foundation nav models; open-vocabulary 3D scene graphs (ConceptGraphs) |
| **2023–2025** | VLM-native navigation (NavGPT-2); frontier-based zero-shot (VLFM, ESC); hierarchical scene graphs (HOV-SG); multi-robot VLN (Co-NavGPT) |
| **2025–2026** | VLA models (OmniVLA, AsyncVLA); scene-graph retrieval-augmented navigation; navigation world models; closed-loop FM↔SG reasoning |

## Current SOTA and Convergence (2026)

The field is converging on a **three-component stack**:
1. **VLA backbone** (OmniVLA, AsyncVLA, ViNT) — handles low-level perception and control
2. **3D scene graph memory** (ConceptGraphs, HOV-SG) — provides persistent spatial-semantic memory
3. **LLM reasoning loop** (GPT-4, LLaMA) — handles high-level planning and instruction grounding

The open research frontier is how these components should **interact bidirectionally** — this is the core question of closed-loop FM↔SG reasoning.

## Seminal Works

- [[semi-parametric-topological-memory-navigation]] — SPTM: non-metric topological memory for unseen-environment navigation (Imp 4, ICLR 2018)
- [[ving-learning-open-world-navigation-visual]] — ViNG: first real-outdoor topological-graph navigator from offline data; introduces negative mining + graph pruning (Imp 4, ICRA 2021)
- [[rapid-exploration-open-world-navigation-latent]] — RECON: VIB latent-goal model + topological graph for open-world outdoor exploration (Imp 4, CoRL 2021)
- [[viking-vision-based-kilometer-scale-navigation]] — ViKiNG: physical A* search + geographic-hint heuristic for km-scale navigation; the framework ViNT Section 4 inherits (Imp 4, RSS 2022)
- [[vint-foundation-model-visual-navigation]] — ViNT: visual navigation foundation model (Imp 5)
- [[say-grounding-language-robotic-affordances]] — SayCan: LLM + affordance grounding (Imp 5)
- [[conceptgraphs-open-vocabulary-3d-scene-graphs]] — open-vocabulary 3D scene graphs (Imp 4)
- [[hierarchical-open-vocabulary-3d-scene-graphs]] — HOV-SG: hierarchical scene graphs (Imp 4)
- [[gnm-general-navigation-model-drive-any]] — GNM: cross-embodiment foundation model (Imp 4)
- [[navgpt-explicit-reasoning-vision-language-navigation]] — NavGPT: LLM explicit reasoning (Imp 4)
- [[sayplan-grounding-large-language-models-using]] — SayPlan: LLM planning over 3D SG (Imp 4)
- [[sg-nav-online-3d-scene-graph]] — SG-Nav: online SG prompting for zero-shot ObjectNav (Imp 4)
- [[lm-nav-robotic-navigation-large-pre]] — LM-Nav: language + visual foundation model routing (Imp 4)

## Open Problems

1. **Closed-loop FM↔SG reasoning**: bidirectional interaction between foundation model predictions and scene graph state for disambiguation, validation, and error recovery
2. **Online scene graph construction at navigation speed**: current pipelines are too slow for real-time agents
3. **Failure detection and recovery**: systems lack mechanisms to detect when they are lost and recover gracefully
4. **Instruction-following for long-horizon tasks**: 10+ step tasks with compound spatial relations remain hard
5. **Generalization from sim to real**: most benchmarks are simulation; real-robot deployment is still rare
