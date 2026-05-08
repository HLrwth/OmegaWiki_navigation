---
title: "Web-Scale Human Trajectory Learning"
aliases: ["web-scale navigation data", "in-the-wild human walking videos", "human trajectory pretraining"]
tags: [robot-learning, navigation, data-scaling, imitation-learning, web-data]
maturity: emerging
key_papers:
  - citywalker-learning-embodied-urban-navigation-web
  - urbannav
  - lelan-learning-language-conditioned-navigation-policy
  - learning-drive-anywhere-model-based-reannotation
first_introduced: "CityWalker, 2025"
date_updated: 2026-05-07
related_concepts:
  - topological-map
  - navigation-world-model
  - model-based-reannotation
---

## Definition

Web-scale human trajectory learning uses large collections of in-the-wild human egocentric videos as supervision for robot navigation policies. The key challenge is not only scale, but compatibility: human videos must be pose-labeled, filtered, reannotated, or language-grounded so that they resemble what a robot can safely observe and execute.

## Intuition

Robot navigation data is expensive because it requires real robot rollouts. Human walking videos are abundant, but raw videos include head turns, pitch changes, crowds, unsafe behavior, and unstable objects. A useful pipeline must turn this noisy web data into short, robot-like local navigation examples.

## Pattern

1. Recover local camera motion from egocentric video.
2. Filter clips for forward-facing robot compatibility and safety.
3. Detect stable reachable landmarks.
4. Optionally attach language to landmarks or goals.
5. Train a local navigation policy and fine-tune with a small amount of robot data.

## Known limitations

- Depends on visual odometry and annotation quality.
- Human motion and robot dynamics remain mismatched after filtering.
- Local trajectory learning does not by itself solve long-horizon exploration or city-scale route planning.

## Key papers

- [[urbannav]]
- [[citywalker-learning-embodied-urban-navigation-web]]: uses DPVO visual odometry to turn 2,000 hours of city walking/driving videos into local point-goal urban navigation supervision.
- [[lelan-learning-language-conditioned-navigation-policy]]: labels action-free egocentric robot/YouTube/human-walking videos with object-language prompts, 3D object poses, and navigation-foundation-model actions.
- [[learning-drive-anywhere-model-based-reannotation]]: uses MBRA to synthesize robot-compatible actions for passive sources including FrodoBots-2K and LeLaN-listed YouTube videos.
