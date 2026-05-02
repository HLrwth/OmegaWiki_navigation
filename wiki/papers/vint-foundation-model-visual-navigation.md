---
title: "ViNT: A Foundation Model for Visual Navigation"
slug: "vint-foundation-model-visual-navigation"
arxiv: "2306.14846"
venue: "CoRL"
year: 2023
tags: [foundation-model, visual-navigation, transformer, cross-embodiment, goal-conditioned, prompt-tuning]
importance: 5
date_added: 2026-05-01
source_type: tex
s2_id: ""
keywords: [ViNT, foundation model, visual navigation, cross-robot, goal-reaching, diffusion exploration, prompt-tuning, GNM]
domain: Robotics
code_url: "https://general-navigation-models.github.io"
cited_by: []
---

## Problem

Navigation models are typically trained for specific platforms and datasets. A general-purpose foundation model for visual navigation — that generalizes zero-shot across diverse robot embodiments, environments, and task specifications — does not yet exist.

## Key idea

ViNT (Visual Navigation Transformer): a foundation model for goal-conditioned visual navigation. Trained on hundreds of hours of navigation data from diverse robotic platforms with a general goal-reaching objective. Uses a flexible Transformer architecture for navigational affordance learning. Can be adapted via prompt-tuning (replace goal encoder) to new task modalities (GPS, turn-by-turn directions). Augmented with diffusion-based goal proposals for exploration and long-range heuristics for km-scale navigation.

## Method

Architecture: Transformer-based; takes current observation + goal image as input; outputs waypoints/actions. Training: goal-conditioned objective on diverse navigation datasets (hundreds of hours, multiple robot platforms). Zero-shot deployment: generalizes to unseen environments and embodiments. Adaptation: prompt-tuning replaces goal encoder with task-specific modality encoding. Extensions: diffusion goal proposals for exploration; long-range heuristic for km-scale planning.

## Results

Positive transfer: outperforms specialist models trained on narrower datasets. Zero-shot generalization across environments and robot platforms. Km-scale navigation with long-range heuristics. Downstream task adaptation with minimal data.

## Limitations

Goal-conditioned: requires goal image or suitable goal encoding — does not handle purely language-described goals out of the box. Heavy training data requirement (hundreds of hours).

## Open questions

- Can ViNT be extended to language-conditioned goal specification without separate fine-tuning?
- How does ViNT compare to more recent VLA models on open-world navigation?

## My take

A landmark paper establishing the foundation model paradigm for visual navigation. Diverse training data + flexible goal encoding + prompt-tuning for adaptation is the right recipe. Directly predecessor to GNM and influenced AsyncVLA/OmniVLA.

## Related

- [[vision-language-navigation]]
- [[topological-map]]

## Claims

- supports: [[navigation-foundation-models-outperform-specialist-models]]
