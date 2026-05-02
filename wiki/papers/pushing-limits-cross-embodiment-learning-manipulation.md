---
title: "Pushing the Limits of Cross-Embodiment Learning for Manipulation and Navigation"
slug: "pushing-limits-cross-embodiment-learning-manipulation"
arxiv: "2402.19432"
venue: "RSS"
year: 2024
tags: [cross-embodiment, manipulation, navigation, foundation-model, goal-conditioned, transfer-learning]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: ""
keywords: [cross-embodiment, manipulation, navigation co-training, 18 datasets, mobile manipulator, zero-shot transfer]
domain: Robotics
code_url: "https://extreme-cross-embodiment.github.io"
cited_by: []
---

## Problem

Can robotic policies trained on seemingly very different tasks (navigation vs. manipulation) transfer beneficial knowledge across these domains? How diverse can embodiments in training data be while still facilitating positive transfer?

## Key idea

A single goal-conditioned policy trained on 18 manipulation, navigation, and driving datasets can control arms, quadcopters, quadrupeds, and mobile bases. Co-training with navigation data improves manipulation (20% average improvement) and vice versa. Zero-shot deployment on novel embodiments (mobile manipulator) using navigation + manipulation data alone.

## Method

Unified goal-conditioned policy (goal image input). Training data: 18 heterogeneous datasets across manipulation, navigation, and driving. Framed as a unified goal-reaching task. Deployed on robotic arms, wheeled/legged mobile platforms, drones, and mobile manipulators. 1000+ experiments characterizing dataset size, variability, model size, architecture choices.

## Results

20% average improvement on 5 manipulation tasks when co-trained with navigation data vs. manipulation-only. 5-7% improvement on 4 navigation platforms. Zero-shot control of novel mobile manipulator using only navigation+static manipulation data.

## Limitations

Does not support varying degrees of freedom (e.g., multi-fingered hands). Currently goal-image-conditioned only (not language). Mobile bases controlled at heading level not joint level.

## Open questions

- Can language conditioning extend cross-embodiment transfer to instruction-following tasks?
- Does transfer scale with more diverse navigation datasets?

## My take

Strong empirical evidence that navigation and manipulation are complementary for learning. The 20% manipulation improvement from navigation co-training is the most striking result. Authors include Sergey Levine, Dorsa Sadigh, Chelsea Finn — a strong Berkeley/Stanford group.

## Related

- [[gnm-general-navigation-model-drive-any]]
- [[vint-foundation-model-visual-navigation]]
- [[vision-language-navigation]]

## Claims

- supports: [[cross-embodiment-navigation-foundation-model-feasible]]
