---
slug: world-model-supervision-for-navigation
name: "World-Model Supervision for Navigation"
aliases: [world-model pseudo-labeling, imagined-future supervision, world-model teacher]
maturity: emerging
part_of:
  - navigation-world-model
key_papers:
  - worldmap-bootstrapping-world-models
tags: [world-model, teacher-student, trajectory-prediction, vln]
---

## Overview

World-model supervision uses generated future observations as evidence for creating training labels, rather than executing the world model directly as a planner. A teacher lifts imagined futures into spatial memory, grounds task-relevant regions, plans explicitly, and distills the result into a smaller policy or trajectory model.

## Why it matters

Raw generated video can look plausible while still being hard to use for control. The supervision pattern inserts a grounding and planning layer between imagination and learning, which makes the generated data more actionable and easier to filter.

## Key paper

- [[worldmap-bootstrapping-world-models]]: converts world-model-generated videos into semantic-spatial memory, target/obstacle BEV maps, fast-marching-method paths, and pseudo-labels for a multi-hypothesis trajectory student.

## Open questions

This concept is still mostly open-loop. The next test is whether teacher-generated supervision improves closed-loop policies that must replan under localization error, collisions, and changing observations.
