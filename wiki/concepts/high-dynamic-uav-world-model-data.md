---
title: "High-Dynamic UAV World Model Data"
aliases: ["6-DoF UAV video data", "aerial world-model data"]
tags: [world-model, uav, video, dataset, 6dof-motion]
maturity: emerging
key_papers:
  - motionscape-dynamic-uav-dataset
first_introduced: "2026"
date_updated: 2026-05-06
related_concepts:
  - navigation-world-model
---

## Definition

High-dynamic UAV world model data consists of aerial video with rapid 6-DoF camera motion, large viewpoint changes, semantic captions, and camera trajectory metadata.

This data is meant to train or evaluate world models under motion distributions that are missing from ground vehicles, smooth egocentric video, and small-workspace robot datasets.

## Key paper

- [[motionscape-dynamic-uav-dataset]]: Builds MotionScape, a real-world 4K UAV video dataset with more than 4.5M frames, semantic annotations, and recovered relative camera trajectories.

## Known limitations

Recovered monocular trajectories may have scale ambiguity and tracking failures. The central open question is whether this data improves trained aerial world models, not only diagnostic video continuation.
