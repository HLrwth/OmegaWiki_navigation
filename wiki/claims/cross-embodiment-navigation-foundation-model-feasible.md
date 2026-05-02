---
slug: cross-embodiment-navigation-foundation-model-feasible
statement: "A single navigation foundation model trained across quadrupeds, drones, wheeled robots, and vehicles can achieve competitive SOTA performance on diverse benchmarks without task-specific fine-tuning."
tags: [foundation-model, cross-embodiment, navigation, multi-task]
confidence: 0.80
status: supported
source_papers:
  - slug: embodied-navigation-foundation-model
    relation: supports
---

## Evidence

- source: embodied-navigation-foundation-model
  type: supports
  notes: NavFoM achieves SOTA or competitive results on 7 navigation benchmarks trained with 8M samples across 4 embodiment types (quadruped, drone, wheeled, vehicle).

## Linked ideas

## Notes

Generalizing across embodiment types without task-specific fine-tuning has been a long-standing open challenge. NavFoM's success provides the first strong empirical evidence that this is feasible at scale.
