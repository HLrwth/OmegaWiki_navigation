---
title: "DVGT-2: Vision-Geometry-Action Model for Autonomous Driving at Scale"
slug: "zuo-et-al-2026-dvgt"
arxiv: "2604.00813"
venue: "ECCV"
year: 2026
tags: [autonomous-driving, vision-geometry-action, trajectory-planning, 3d-reconstruction, streaming]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: ["DVGT-2", "streaming visual geometry transformer", "pointmap prediction", "ego pose", "trajectory planning", "multi-view"]
domain: CV
code_url: "https://wzzheng.net/DVGT-2"
cited_by: []
---

## Problem

End-to-end autonomous driving requires jointly predicting 3D geometry (pointmaps), ego poses, and future trajectories from multi-view images. Existing methods process these tasks sequentially or independently, losing cross-task synergies.

## Key idea

DVGT-2 is a streaming visual geometry transformer that jointly and autoregressively predicts 3D pointmaps, ego poses, and future trajectory waypoints from multi-view images in an online manner.

## Method

A streaming transformer architecture processes multi-view images and autoregressively generates: (1) 3D pointmaps for geometric reconstruction, (2) ego poses for localization, and (3) trajectory waypoints for planning. The three prediction heads share a unified transformer backbone, enabling joint learning.

## Results

State-of-the-art among VLM-based methods on nuScenes open-loop evaluation and Bench2Drive closed-loop benchmark. Joint training on geometry and planning tasks provides mutual benefit.

## Limitations

Designed for autonomous driving; applicability to indoor robot navigation is unclear. Requires synchronized multi-view cameras. Streaming design may struggle with sudden scene changes.

## Open questions

Can the streaming VGA architecture extend to indoor robots? How does it handle severe occlusions or adverse weather?

## My take

Interesting unification of geometry, localization, and planning in one model. The streaming/online design is practical for real deployment. Relevant as a reference for unified action-geometry models in embodied navigation.

## Related

- [[scene-graph]] (concept)
