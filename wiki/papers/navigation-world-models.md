---
title: "Navigation World Models"
slug: "navigation-world-models"
arxiv: "2412.03572"
venue: "CVPR"
year: 2025
tags: [world-model, video-generation, navigation, diffusion-transformer, planning, model-predictive-control]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: "9ca72cef4487494cd835e7abca65794407db62ee"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 206
keywords: [NWM, navigation world model, CDiT, conditional diffusion transformer, egocentric video, trajectory planning]
domain: Robotics
code_url: "https://amirbar.net/nwm"
cited_by: []
---

## Problem

Supervised navigation policies have fixed behavior after training and cannot dynamically incorporate new constraints (e.g., "no left turns"). They also cannot allocate more computation to harder problems. A model that can simulate future trajectories for flexible planning is needed.

## Key idea

NWM: a Navigation World Model using a Conditional Diffusion Transformer (CDiT) trained on diverse egocentric videos from robots and humans (1B parameters). NWM predicts future visual observations given past observations and actions, enabling trajectory planning via simulation — either from scratch (MPC) or by ranking trajectories from an external policy.

## Method

Architecture: CDiT (Conditional Diffusion Transformer) — linear complexity w.r.t. number of context frames, 4x fewer FLOPs than standard DiT. Training: diverse egocentric videos + navigation actions from various robotic and human agents + unlabeled Ego4D data. Planning: (1) MPC from scratch or (2) ranking trajectories from external policy (e.g., NoMaD). Goal-image similarity scoring determines trajectory quality.

## Results

SOTA standalone performance on visual navigation benchmarks. Competitive when combined with existing policies. Demonstrated in known environments (trajectory planning) and unknown environments (imagining trajectories from a single image).

## Limitations

Requires large-scale egocentric video data. Diffusion-based planning is computationally intensive. Single-image imagination in unknown environments is less reliable than in known settings.

## Open questions

- Can NWM be extended to language-conditioned navigation?
- How does CDiT scale to longer horizon planning (more steps)?

## My take

An elegant approach to flexible navigation planning via world models. The CDiT architecture is well-designed for scalability. The ability to dynamically incorporate constraints during planning is a major advantage over fixed policies. 203 citations reflects strong community reception.

## Related

- [[vision-language-navigation]]
- [[navigation-world-model]]
- [[vint-foundation-model-visual-navigation]]

## Claims

- supports: [[world-model-planning-enables-constraint-flexible-navigation]]
