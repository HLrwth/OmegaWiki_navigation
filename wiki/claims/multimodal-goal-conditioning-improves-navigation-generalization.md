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
    detail: "OmniVLA reports language SR 0.73, 2D-pose SR 0.95, and egocentric-image SR 1.00, while the smaller OmniVLA-edge multi-modal ablation reaches language SR 0.60, 2D-pose SR 0.91, egocentric-image SR 1.00, and satellite-image SR 0.57."
conditions: "Evaluated in real-world robot navigation settings with about 9,500 hours of training data across 10 platforms; language remains weaker than pose/image goals."
date_proposed: 2026-04-30
date_updated: 2026-05-06
---

## Statement

Training navigation policies jointly on multiple goal modalities (language, image, pose) with randomized fusion improves generalization compared to single-modality training.

## Evidence summary

OmniVLA outperforms specialist or smaller VLA baselines across the paper's language, pose, and egocentric-image real-world navigation evaluations. The OmniVLA-edge ablation also shows that a jointly trained omni-modal model handles language, 2D pose, egocentric image, and satellite image better than isolated single-modality training in the reported setup.

## Conditions and scope

Holds for the OmniVLA setup with diverse cross-embodiment data and modality dropout. The claim is weaker for language than for pose/image goals, because language behavior-following remains substantially harder.

## Linked ideas

## Open questions

- Does this benefit scale to outdoor/diverse environments?
