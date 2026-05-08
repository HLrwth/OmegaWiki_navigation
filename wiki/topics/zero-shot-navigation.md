---
title: "Zero-Shot Navigation with Foundation Models"
tags: [zero-shot, foundation-models, VLM, LLM, navigation, embodied-ai]
my_involvement: reading
sota_updated: 2026-05-02
key_venues: [CVPR, NeurIPS, ICLR, CoRL, IROS]
related_topics:
  - vision-language-navigation
  - object-goal-navigation
key_concepts:
  - open-vocabulary-perception
  - topological-map
---

## Overview

Zero-shot navigation uses pre-trained foundation models — VLMs, LLMs, or general navigation policies — to navigate without task-specific training or fine-tuning. The agent leverages the broad knowledge encoded in these models at inference time, composing them into a navigation pipeline rather than learning a navigation-specific policy.

**Why zero-shot matters**: task-specific training datasets are expensive to collect, environment-specific, and brittle to distribution shift. Zero-shot agents can generalize to novel object categories, environments, and instruction types that would require expensive re-training for supervised agents.

## Two Flavors of Zero-Shot Navigation

### 1. Foundation Model Composition (modular)
Combine off-the-shelf models: CLIP for semantic frontier scoring, GPT for instruction parsing, SAM for object grounding. Each component does what it was trained for; the pipeline glues them together.

Representative systems: VLFM (VLM-scored frontiers), ESC (soft commonsense constraints), CoWs on Pasture (CLIP + frontier exploration), NavGPT (GPT-4 as explicit planner).

### 2. General Navigation Foundation Models (policy-level)
Train on massive diverse robot datasets to learn a navigation prior that transfers zero-shot across robots, environments, and goals. The model learns *how to navigate* in general, not how to navigate a specific environment.

Representative: GNM (cross-embodiment), ViNT (visual goal-conditioned), NWM (Navigation World Model with MPC).

## Timeline

| Year | Key developments |
|------|-----------------|
| **2022** | CLIP-Nav: CLIP similarity for zero-shot VLN; CoWs on Pasture: CLIP frontier scoring for ObjectNav |
| **2022** | LM-Nav: LLM waypoint planning + ViNT for local navigation |
| **2023** | VLFM: VLM-scored semantic frontiers; ESC: soft commonsense constraints from LLMs; NavGPT: GPT-4 as explicit VLN planner |
| **2023** | GNM/ViNT: general navigation foundation models on 60M+ image-action pairs |
| **2024** | NavGPT-2: VLM-native navigation; MapGPT: topological map prompting; VLN-Game: equilibrium search |
| **2025–2026** | OmniVLA/AsyncVLA: multi-modal VLA navigation; NWM: world model-based trajectory planning |

## Key Papers in This Corpus

| Paper | Contribution |
|-------|-------------|
| [[say-grounding-language-robotic-affordances]] | SayCan: affordance-grounded LLM planning (foundational) |
| [[cows-pasture-baselines-benchmarks-language-driven]] | CLIP zero-shot ObjectNav baselines; reveals both strengths and limits |
| [[lm-nav-robotic-navigation-large-pre]] | LLM topological routing + ViNT local navigation |
| [[vint-foundation-model-visual-navigation]] | ViNT: universal visual navigation goal-conditioned foundation model |
| [[gnm-general-navigation-model-drive-any]] | GNM: cross-embodiment general navigation (60M steps) |
| [[esc-exploration-soft-commonsense-constraints-zero]] | ESC: soft commonsense for zero-shot object navigation |
| [[navgpt-explicit-reasoning-vision-language-navigation]] | NavGPT: GPT-4 explicit chain-of-thought reasoning for VLN |
| [[navigation-world-models]] | NWM: MPC trajectory planning via video diffusion model |

## Strengths vs. Limitations

**Strengths**:
- Generalizes to novel objects, environments, and instructions without re-training
- Benefits immediately from improvements to underlying foundation models
- Transparent and interpretable when LLM reasoning is explicit (NavGPT)

**Limitations**:
- Lower task-specific performance than specialized supervised agents (on known benchmarks)
- Foundation model API latency adds significant per-step delay
- LLM reasoning is verbose and expensive — unsuitable for fast real-time control loops
- CLIP-based scoring is sensitive to prompt phrasing and viewpoint

## Relationship to Scene Graph Memory

Zero-shot systems and scene graph memory are **complementary, not competing**. The strongest recent systems combine both:
- Use a foundation model for semantic understanding and high-level planning
- Use a scene graph as structured memory that the foundation model queries and updates

SG-Nav, SayPlan, and FSR-VLN all demonstrate this combination. The open question — central to your research — is how to make this interaction **bidirectional and closed-loop** rather than one-shot or one-directional.
