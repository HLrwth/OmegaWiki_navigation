---
title: "GNM: A General Navigation Model to Drive Any Robot"
slug: "gnm-general-navigation-model-drive-any"
arxiv: ""
venue: "ICRA"
year: 2023
tags: [foundation-model, cross-embodiment, navigation, multi-robot, heterogeneous-data, goal-conditioned]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: ""
keywords: [GNM, general navigation model, omnipolicy, cross-robot, 60 hours, 6 robots, heterogeneous datasets]
domain: Robotics
code_url: "https://sites.google.com/view/drive-any-robot"
cited_by: []
---

## Problem

Navigation policies trained on single-robot datasets generalize poorly to new embodiments. Each robot requires separate data collection, causing "fragmentation" in research progress.

## Key idea

GNM: a single goal-conditioned visual navigation model (omnipolicy) trained on 60 hours of navigation trajectories from 6 distinct robots. Key design decisions: temporal context, standardized action spaces. An omnipolicy from heterogeneous datasets outperforms any single-dataset policy. Deployed zero-shot to new robots including underactuated quadrotors.

## Method

Goal-conditioned visual navigation policy. Training data: 60 hours from 6 distinct robots. Standardized action spaces for cross-robot compatibility. Temporal context for richer observations. Zero-shot deployment on novel robots without robot-specific fine-tuning.

## Results

Omnipolicy outperforms single-dataset policies. Robust to degraded sensing and actuation. Successfully deployed on new robots including underactuated quadrotor.

## Limitations

Limited to visually similar navigation environments. Standardized action space may not capture all embodiment-specific dynamics. 60 hours is moderate scale compared to later foundation models.

## Open questions

- How does GNM scale to more diverse embodiments (e.g., aerial + ground + legged in one model)?
- Can GNM be extended to language-conditioned goals?

## My take

GNM is an important early step toward navigation foundation models. The omnipolicy insight — that diverse data beats specialized data — directly inspired ViNT and later work. Authors include Sergey Levine, making this a key Berkeley contribution.

## Related

- [[vint-foundation-model-visual-navigation]]
- [[embodied-navigation-foundation-model]]
- [[vision-language-navigation]]

## Claims

- supports: [[navigation-foundation-models-outperform-specialist-models]]
