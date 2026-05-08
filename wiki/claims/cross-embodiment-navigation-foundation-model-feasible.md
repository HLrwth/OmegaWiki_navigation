---
title: "Cross-Embodiment Navigation Foundation Models Are Feasible"
slug: cross-embodiment-navigation-foundation-model-feasible
statement: "A single navigation foundation model trained across quadrupeds, drones, wheeled robots, and vehicles can achieve competitive SOTA performance on diverse benchmarks without task-specific fine-tuning."
tags: [foundation-model, cross-embodiment, navigation, multi-task]
confidence: 0.80
status: supported
source_papers:
  - slug: embodied-navigation-foundation-model
    relation: supports
  - slug: pushing-limits-cross-embodiment-learning-manipulation
    relation: supports
---

## Statement

A single goal-conditioned navigation policy can generalize across substantially different mobile embodiments, and cross-embodiment data mixtures can make this transfer practical without task-specific fine-tuning for every robot.

The strongest version of this claim is navigation-specific. Evidence from manipulation is more qualified: manipulation transfer still depends on manipulation-domain data, but the cross-embodiment policy in [[pushing-limits-cross-embodiment-learning-manipulation]] shows that navigation, driving, and manipulation data can be co-trained in one visual goal-reaching policy.

## Evidence

- source: embodied-navigation-foundation-model
  type: supports
  notes: NavFoM achieves SOTA or competitive results on 7 navigation benchmarks trained with 8M samples across 4 embodiment types (quadruped, drone, wheeled, vehicle).
- source: pushing-limits-cross-embodiment-learning-manipulation
  type: supports
  notes: A single goal-conditioned checkpoint controls multiple navigation embodiments and reports 80% average success across 2 navigation tasks on 4 embodiments, with zero-shot transfer to DJI Tello and Mobile ALOHA as new embodiments. The paper also shows cross-domain co-training with manipulation/navigation/driving, though manipulation still relies on manipulation-domain training data.

## Linked ideas

## Notes

Generalizing across embodiment types without task-specific fine-tuning has been a long-standing open challenge. NavFoM's success provides the first strong empirical evidence that this is feasible at scale.
