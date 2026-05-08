---
title: "AsyncVLA: An Asynchronous VLA for Fast and Robust Navigation on the Edge"
slug: "hirose-et-al-2026-asyncvla"
arxiv: ""
venue: "arXiv"
year: 2026
tags: [vla, robot-navigation, edge-computing, asynchronous, hierarchical-control, real-time]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "5497bc11f1b7274fe5cf52ad878dfa32d5eebdec"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 4
keywords: ["AsyncVLA", "asynchronous control", "Edge Adapter", "hierarchical control", "communication delay", "OmniVLA"]
key_concepts: [async-hierarchical-vla-overcomes-latency-for-navigation, omni-modal-goal-conditioning]
related_papers:
  - hirose-et-al-2025-omnivla
  - asyncshield-edge-adapter-vla
  - vint-foundation-model-visual-navigation
  - gnm-general-navigation-model-drive-any
domain: Robotics
code_url: "https://asyncvla.github.io"
cited_by: []
---

## Problem

Large VLA navigation models carry useful visual-language knowledge, but their inference latency breaks the tight feedback loop needed by mobile robots. The problem is worse when the model runs on a remote workstation: the robot must act from stale observations while the world, pedestrians, and occlusions keep changing.

## Key idea

AsyncVLA turns OmniVLA into a nested fast-slow controller. The large VLA runs as the slow outer loop on a workstation and supplies high-level semantic guidance. A compact onboard **Edge Adapter** runs as the fast inner loop, consumes the most recent robot observation, and adapts the action token guidance before producing control actions.

## Method

- **Base policy:** the slow model is OmniVLA, about 8.27B parameters, running on a workstation.
- **Edge Adapter:** a 76M-parameter onboard policy projects the base VLA token space into a smaller token space, uses recent local observations, and predicts the navigation action chunk at higher frequency.
- **Training schedule:** the paper first trains the Edge Adapter, then fine-tunes the base VLA plus Edge Adapter end-to-end to align asynchronous streams.
- **Dynamic trajectory re-weighting:** because available navigation datasets contain few dynamic interactions, the authors up-weight moments where the robot must deviate from the base policy to avoid dynamic obstacles.
- **Inference:** the base VLA runs at about 5 Hz on an RTX 4090 workstation, while the Edge Adapter runs at about 8 Hz on a Jetson Orin edge controller. The design explicitly handles both inference delay and WiFi/network latency.

## Results

- In real-world quantitative analysis, AsyncVLA reports 2D-pose SR 0.85, time 59.18s, static collisions 0.10, dynamic collisions 0.10, and language-following 0.75.
- In the same table, OmniVLA reports SR 0.45, time 70.73s, static collisions 0.30, dynamic collisions 1.05, and language-following 0.83. OmniVLA-edge reports SR 0.25, time 80.07s, static collisions 0.60, dynamic collisions 1.00, and language-following 0.50.
- The "Ours without E2E" ablation reaches only SR 0.25, supporting the paper's claim that end-to-end alignment between the VLA and Edge Adapter is important.
- In the artificial latency analysis, the paper evaluates 0.2s, 2.0s, and 5.0s workstation delays. AsyncVLA maintains robust goal-reaching because the Edge Adapter acts from current observations, while OmniVLA degrades as actions are conditioned on stale observations.
- The abstract summarizes the headline result as a 40% higher success rate than state-of-the-art baselines under communication delays up to 6 seconds.

## Limitations

- The base VLA must have open weights because the method depends on end-to-end fine-tuning; the discussion calls this out as a limitation.
- The method still uses a workstation plus robot edge controller, so deployment depends on communication infrastructure even though the Edge Adapter reduces latency sensitivity.
- Dynamic-interaction training data is scarce; the authors explicitly list richer dynamic data sources, such as human video, as future work.
- The paper is focused on vision/language navigation, not manipulation or full general robot control.

## Open questions

- Can the Edge Adapter be trained without end-to-end fine-tuning of the large base VLA?
- What happens under intermittent connectivity rather than fixed or smoothly varying latency?
- Can the same asynchronous split be combined with safety-constrained adapters such as [[asyncshield-edge-adapter-vla]]?

## My take

This is the deployment-pressure paper after OmniVLA. OmniVLA shows that a VLA can unify goal modalities; AsyncVLA shows that the useful VLA needs a fast inner loop before it can be trusted on a moving robot. The most important empirical detail is that "without E2E" collapses to the same SR as OmniVLA-edge, so the Edge Adapter is not just a wrapper around frozen semantics.

## Related

- [[hirose-et-al-2025-omnivla]]: AsyncVLA directly extends OmniVLA, preserving omni-modal goal conditioning while addressing latency and dynamic-obstacle response.
- [[asyncshield-edge-adapter-vla]]: both use an edge-side adapter for delayed VLA outputs. AsyncVLA jointly trains the VLA/adapter as a nested controller; AsyncShield is framed as a plug-and-play safety and temporal realignment layer for cloud VLAs.
- [[vint-foundation-model-visual-navigation]] and [[gnm-general-navigation-model-drive-any]]: AsyncVLA inherits this Berkeley navigation foundation-model lineage through OmniVLA's data/model design, but shifts the research question from "can one model navigate across robots/goals?" to "can it do so under real-time latency?"
