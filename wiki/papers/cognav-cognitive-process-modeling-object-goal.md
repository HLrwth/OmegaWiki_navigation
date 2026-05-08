---
title: "CogNav: Cognitive Process Modeling for Object Goal Navigation with LLMs"
slug: "cognav-cognitive-process-modeling-object-goal"
arxiv: ""
venue: "CVPR"
year: 2025
tags: [object-goal-navigation, LLM, cognitive-modeling, finite-state-machine, embodied-ai]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "6b3890df023d2b63108dcc33d28b087faa77f416"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 36
keywords: [CogNav, ObjectNav, cognitive map, finite state machine, LLM, HM3D, RoboTHOR]
domain: Robotics
code_url: "https://yhancao.github.io/CogNav/"
cited_by: []
---

## Problem

Object goal navigation (ObjectNav) requires both perceptual and cognitive processes. While perception has advanced rapidly via visual foundation models, cognitive modeling remains constrained to implicit simulator learning or hand-coded heuristic rules — both of which generalize poorly to new environments.

## Key idea

CogNav: model the cognitive process of ObjectNav using a finite state machine (FSM) with fine-grained cognitive states (exploration → identification). State transitions are driven by an LLM prompted with a dynamically updated heterogeneous cognitive map (spatial + semantic scene information). The cognitive map itself is maintained and corrected by the LLM.

## Method

Heterogeneous cognitive map: stores observed objects, spatial relations, and frontier information, updated at each step. LLM reasons about current state and determines which state to transition to. FSM states include: exploring frontiers, investigating candidate regions, approaching target, identifying target. Evaluated on HM3D, MP3D, and RoboTHOR benchmarks.

## Results

At least 14% relative improvement in ObjectNav success rate over state-of-the-art on all three benchmarks (HM3D, MP3D, RoboTHOR).

## Limitations

LLM-based state transitions add computational overhead. Performance depends on quality of the cognitive map construction. Evaluation in simulation only.

## Open questions

- Can CogNav generalize to real-robot ObjectNav with noisy sensing?
- How does the FSM design scale to more complex multi-object tasks?

## My take

A principled approach to bridging neuroscience-inspired cognitive modeling with LLM reasoning for ObjectNav. The FSM provides structured interpretability while the LLM provides flexibility. The heterogeneous cognitive map is a practical contribution.

## Related

- [[topological-map]]
- [[open-vocabulary-perception]]
- [[llm-skill-affordance-grounding]]

## Claims

- supports: [[cognitive-state-machines-improve-objectnav]]
