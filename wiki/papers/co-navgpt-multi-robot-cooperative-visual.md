---
title: "Co-NavGPT: Multi-Robot Cooperative Visual Semantic Navigation Using Vision Language Models"
slug: "co-navgpt-multi-robot-cooperative-visual"
arxiv: ""
venue: "IEEE RA-L"
year: 2025
tags: [multi-robot, VLM, cooperative-navigation, object-goal-navigation, frontier-exploration, zero-shot]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: ""
keywords: [Co-NavGPT, multi-robot, cooperative navigation, VLM global planner, frontier assignment, HM3D, quadrupedal]
domain: Robotics
code_url: "https://sites.google.com/view/co-navgpt2"
cited_by: []
---

## Problem

Most navigation approaches are designed for single-robot settings and lack commonsense reasoning. Multi-robot visual target navigation requires coordinated frontier exploration with semantic understanding — without task-specific training.

## Key idea

Co-NavGPT: uses a VLM as a global planner for multi-robot cooperative visual target navigation. Aggregates sub-maps from multiple robots into a unified global map with robot states and frontier regions. The VLM assigns frontiers to each robot to coordinate efficient exploration. No task-specific training required.

## Method

Multi-robot sub-map aggregation: merge individual robot maps into a global occupancy+semantic map. Frontier encoding: represent each frontier with semantic context from the global map. VLM global planner: prompts VLM with global map state + robot positions → assigns frontier to each robot. No training; uses VLM priors directly. Evaluated on HM3D with quadrupedal robots in real world.

## Results

Outperforms existing multi-robot navigation baselines on HM3D in SR and navigation efficiency (zero-shot). Ablation confirms VLM semantic priors are key. Real-world validation with quadrupedal robots.

## Limitations

VLM planning adds latency between frontier assignments. Global map aggregation assumes reliable communication between robots. Evaluation limited to object goal tasks.

## Open questions

- How does Co-NavGPT scale to larger robot teams (>4 robots)?
- Can the global map be replaced by a scene graph for richer semantic frontier scoring?

## My take

A natural extension of VLM-based navigation to multi-robot settings. The global-planner paradigm (VLM assigns work to each robot) is clean and practical. Real-world quadruped demos are a plus.

## Related

- [[vision-language-navigation]]
- [[navgpt-explicit-reasoning-vision-language-navigation]]
- [[open-vocabulary-perception]]

## Claims

- supports: [[vlm-global-planner-enables-zero-shot-multi-robot-navigation]]
