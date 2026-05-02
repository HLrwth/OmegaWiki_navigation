---
title: "Embodied Navigation Foundation Model (NavFoM)"
slug: "embodied-navigation-foundation-model"
arxiv: ""
venue: "ICLR"
year: 2025
tags: [foundation-model, cross-embodiment, navigation, multi-task, VLM, quadruped, drone, autonomous-driving]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: ""
keywords: [NavFoM, navigation foundation model, cross-embodiment, 8M samples, VLN, ObjectNav, tracking, autonomous driving]
domain: Robotics
code_url: "https://pku-epic.github.io/NavFoM-Web/"
cited_by: []
---

## Problem

VLM-based navigation approaches remain confined to narrow task settings and embodiment-specific architectures. A cross-embodiment, cross-task navigation foundation model that handles quadrupeds, drones, wheeled robots, and vehicles — without task-specific fine-tuning — is lacking.

## Key idea

NavFoM: a Navigation Foundation Model trained on 8M samples across quadrupeds, drones, wheeled robots, and vehicles, spanning VLN, object searching, target tracking, and autonomous driving. Unified architecture with identifier tokens for camera view and temporal context. Dynamic observation token sampling for deployment under token budget constraints.

## Method

Architecture: VLM-based unified model; identifier tokens encode embodiment camera configuration and task temporal horizon; dynamic token sampling under budget. Training: 8M samples across 4 embodiment types and diverse tasks. Evaluation: 7 public benchmarks; real-world deployment on multiple robot platforms.

## Results

SOTA or highly competitive on 7 navigation benchmarks without task-specific fine-tuning. Real-world deployment confirms generalizability.

## Limitations

Requires very large training dataset (8M samples). Dynamic token sampling may lose detail in complex scenes. Evaluation mix of tasks and embodiments makes individual performance comparison difficult.

## Open questions

- Does NavFoM's cross-embodiment transfer improve or degrade performance on specialized tasks?
- How does it scale with additional embodiment types?

## My take

A significant step toward a universal navigation foundation model. The identifier token approach for embodiment conditioning is elegant. 8M samples and 4 embodiment types is impressive scale, though the breadth may limit depth for any individual task.

## Related

- [[vision-language-navigation]]
- [[vint-foundation-model-visual-navigation]]
- [[topological-map]]

## Claims

- supports: [[navigation-foundation-models-outperform-specialist-models]]
- supports: [[cross-embodiment-navigation-foundation-model-feasible]]
