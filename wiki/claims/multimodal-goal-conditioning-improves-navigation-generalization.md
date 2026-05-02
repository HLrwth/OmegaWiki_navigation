---
title: "Training with multiple goal modalities improves navigation policy generalization"
slug: "multimodal-goal-conditioning-improves-navigation-generalization"
status: weakly_supported
confidence: 0.68
tags: [vla, robot-navigation, multi-modal, goal-conditioned]
domain: Robotics
source_papers: ["hirose-et-al-2025-omnivla"]
evidence:
  - source: "hirose-et-al-2025-omnivla"
    type: supports
    strength: moderate
    detail: "OmniVLA outperforms single-modality specialist baselines across all goal modalities in navigation."
conditions: "Evaluated in indoor navigation settings with 9,500+ hours training data."
date_proposed: 2026-04-30
date_updated: 2026-04-30
---

## Statement

Training navigation policies jointly on multiple goal modalities (language, image, pose) with randomized fusion improves generalization compared to single-modality training.

## Evidence summary

OmniVLA outperforms specialist baselines across all goal modalities on indoor navigation tasks.

## Conditions and scope

Holds for VLA-scale models with sufficient diverse training data.

## Linked ideas

## Open questions

- Does this benefit scale to outdoor/diverse environments?
