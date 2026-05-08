---
title: "PONI: Potential Functions for ObjectGoal Navigation with Interaction-free Learning"
slug: "poni-potential-functions-objectgoal-navigation-interaction"
arxiv: ""
venue: "CVPR"
year: 2022
tags: [objectnav, modular-navigation, potential-function, semantic-map, interaction-free, sample-efficiency]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "0c6af0a9da38e4af39f54d5a1455a76e38f008c9"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 243
keywords: [PONI, potential function, objectgoal navigation, semantic map, modular, interaction-free learning, 1600x less compute]
domain: Robotics
code_url: "https://vision.cs.utexas.edu/projects/poni/"
cited_by: []
---

## Problem

ObjectGoal navigation via end-to-end RL is computationally expensive (multi-GPU, multi-day training) and generalizes poorly. The "where to look?" question should not require interactive reward-based learning.

## Key idea

PONI disentangles ObjectNav into "where to look?" (perception-only, learned with supervised learning on passive semantic maps) and "how to navigate?" (handled by a separate planner). A network predicts two complementary potential functions on 2D semantic maps to guide exploration toward unseen objects — no environment interactions needed during training.

## Method

Potential function network trained on top-down semantic maps using supervised learning (no RL, no interaction). Two complementary potential functions are predicted at map frontiers. Integrated into a modular framework for full ObjectNav. Evaluated on Gibson and Matterport3D.

## Results

SOTA ObjectNav on Gibson and MP3D. Up to 1,600x less computational cost for training compared to prior RL-based modular methods.

## Limitations

Relies on semantic map quality. Decoupled training may miss end-to-end fine-tuning opportunities. Potential functions are binary (0-1) which may lose spatial nuance.

## Open questions

- Can potential functions encode richer semantic priors (object co-occurrence statistics)?
- Does the approach transfer to real robots without sim-to-real adaptation?

## My take

Elegant insight that "where to look?" is a perception problem learnable without interaction. The 1,600x compute reduction is remarkable and makes modular ObjectNav much more accessible.

## Related

- [[semantic-map]]
- [[topological-map]]

## Claims

- supports: [[interaction-free-learning-achieves-sota-objectnav-efficiency]]
