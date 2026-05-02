---
title: "OmniVLA: An Omni-Modal Vision-Language-Action Model for Robot Navigation"
slug: "hirose-et-al-2025-omnivla"
arxiv: ""
venue: "ICRA"
year: 2025
tags: [vla, robot-navigation, multi-modal, foundation-model, goal-conditioned, omni-modal]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: ["OmniVLA", "VLA", "omni-modal", "goal conditioning", "navigation foundation model", "modality fusion", "OpenVLA"]
domain: Robotics
code_url: "https://omnivla-nav.github.io"
cited_by: []
---

## Problem

Most robotic navigation policies are trained on a single goal modality (language, image, or coordinate), limiting adaptability when different goal specifications are natural in real-world scenarios.

## Key idea

OmniVLA trains a VLA backbone (OpenVLA-7B) with three goal modalities — 2D poses, egocentric goal images, and natural language — simultaneously using randomized modality fusion, enabling flexible omni-modal goal conditioning.

## Method

Built on OpenVLA-7B. Uses a ViT to encode goal images and a projection layer for goal poses. Randomized modality fusion during training randomly drops modalities, forcing robustness to missing inputs. Trained on 9,500+ hours of navigation data across 10 different robot platforms.

## Results

Outperforms single-modality specialist baselines across all goal modalities. Strong generalization to unseen environments and novel natural language instructions. Demonstrates robustness when some modalities are unavailable.

## Limitations

Large model (7B parameters) has high inference latency. Modality combination performance not always better than strongest single modality. Evaluated primarily in indoor navigation.

## Open questions

Can omni-modal conditioning extend to semantic goal descriptions beyond simple language? How does modality fusion interact with different robot embodiments?

## My take

Important step toward flexible navigation foundation models. Randomized modality fusion is elegant and practical. The 9,500-hour dataset scale is notable. Direct predecessor to AsyncVLA (hirose-et-al-2026-asyncvla).

## Related

- [[open-vocabulary-perception]] (concept)
