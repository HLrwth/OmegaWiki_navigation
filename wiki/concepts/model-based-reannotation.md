---
slug: model-based-reannotation
name: "Model-Based Reannotation"
aliases: [MBRA, model-based relabeling, passive-data action reannotation, synthetic action relabeling]
maturity: emerging
part_of:
  - web-scale-human-trajectory-learning
  - topological-map
key_papers:
  - learning-drive-anywhere-model-based-reannotation
tags: [visual-navigation, imitation-learning, passive-data, action-labeling, cross-embodiment]
---

## Overview

Model-Based Reannotation uses a learned short-horizon model-based expert to generate cleaner action labels for passive navigation data. It is designed for datasets where states are useful but actions are noisy, delayed, suboptimal, or missing.

## Why it matters

Navigation data scale increasingly comes from weak sources: remote teleoperation logs, crowd-sourced robots, dashboard video, and web videos. These sources cover diverse environments, but raw labels may not describe what a small robot should safely do. Reannotation separates visual/environment diversity from low-quality control labels.

## Pattern

1. Start from a small clean robot dataset with high-quality actions.
2. Mix in a much larger passive/noisy dataset for broad state coverage.
3. Train a short-horizon goal-conditioned relabeler with a model-based objective.
4. Use the relabeler to synthesize action chunks for passive trajectories.
5. Distill those labels into a deployment policy.

## Key paper

- [[learning-drive-anywhere-model-based-reannotation]]: introduces MBRA and LogoNav, showing that reannotated passive data can support long-horizon navigation across global environments and multiple embodiments.

## Open questions

The relabeler still needs embodiment constraints and clean-domain anchors. OmniVLA's BDD-V adaptation shows that reannotation recipes may need custom collision masks, velocity limits, and kinematic assumptions when the source data comes from a very different platform.
