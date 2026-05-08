---
title: "OmniNav: A Unified Framework for Prospective Exploration and Visual-Language Navigation"
slug: "omninav-unified-framework-prospective-exploration-visual"
arxiv: ""
venue: "arXiv"
year: 2026
tags: [embodied-navigation, unified-framework, fast-slow, multi-task, waypoint-prediction, VLN, ObjectNav]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "64f11fc3862be57229d31a6b44cfb9f55a287854"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 18
keywords: [OmniNav, unified navigation, fast-slow, waypoint prediction, instruct-goal, object-goal, point-goal, frontier exploration]
domain: Robotics
code_url: "https://github.com/amap-cvlab/OmniNav/"
cited_by: []
---

## Problem

Existing navigation models handle single paradigms (VLN, ObjectNav, PointNav, exploration) with separate architectures, yielding poor generalization across heterogeneous navigation tasks.

## Key idea

OmniNav: a unified framework for instruct-goal, object-goal, point-goal navigation, and frontier exploration in one architecture. Fast-slow design: fast module generates waypoints from short-horizon context; slow module selects next subgoal/subtask using long-horizon observations. Key finding: main bottleneck is general instruction/object understanding, not policy learning — addressed by large-scale multi-task training with image captioning and grounding datasets.

## Method

Unified policy: predicts continuous-space waypoints (coordinates + orientations) at 5 Hz for real-world deployment. Fast module: short-horizon waypoint generation. Slow module: deliberative frontier-based subgoal selection. Multi-task training: joint training on navigation tasks + captioning + grounding datasets for generalization. Real-world deployment validated.

## Results

SOTA across diverse navigation benchmarks. Real-world deployment at 5 Hz. Multi-task training substantially boosts success rate and robustness.

## Limitations

Large-scale multi-task training required. Fast-slow modules add architectural complexity. Evaluation focused on indoor environments.

## Open questions

- How does OmniNav's waypoint prediction compare to action-chunk methods in complex environments?
- Can the captioning/grounding training paradigm be scaled further for even better generalization?

## My take

Confirms the importance of general instruction understanding over specialized policy design. The unified framework + multi-task training insight is practically valuable. Fast-slow design aligns well with efficient inference needs.

## Related

- [[vision-language-navigation]]
- [[topological-map]]
- [[open-vocabulary-perception]]

## Claims

- supports: [[general-instruction-understanding-bottleneck-unified-nav]]
