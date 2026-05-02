---
title: "Multi-task VLA training on diverse embodied navigation tasks improves performance on individual navigation sub-tasks"
slug: "multi-task-vla-synergies-improve-individual-navigation-tasks"
tags: [VLA, multi-task, embodied-navigation, synergy, VLN, ObjectNav]
confidence: 0.75
status: supported
source_papers:
  - uni-navid-video-based-vision-language
date_added: 2026-05-01
---

## Statement

Training a single VLA model jointly on VLN, ObjectNav, EQA, and human-following yields state-of-the-art performance across all tasks, with cross-task synergies improving individual task results compared to task-specific models.

## Evidence

- `{source: uni-navid-video-based-vision-language, type: supports}` — Uni-NaVid achieves SOTA on diverse navigation benchmarks with multi-task training on 3.6M samples, and demonstrates task synergy improvements.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Are the synergy gains driven by scale or by task diversity?
- Would task-specific fine-tuning after multi-task training further improve results?
