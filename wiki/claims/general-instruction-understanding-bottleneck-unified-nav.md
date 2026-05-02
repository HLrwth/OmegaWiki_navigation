---
title: "General instruction and object understanding is the primary bottleneck for unified embodied navigation, not policy learning"
slug: "general-instruction-understanding-bottleneck-unified-nav"
tags: [navigation, instruction-understanding, bottleneck, multi-task, generalization]
confidence: 0.78
status: supported
source_papers:
  - omninav-unified-framework-prospective-exploration-visual
date_added: 2026-05-01
---

## Statement

In unified embodied navigation frameworks, the primary bottleneck to generalization is the quality of general instruction and object understanding rather than navigation policy learning; incorporating large-scale captioning and grounding datasets substantially improves success rate and robustness.

## Evidence

- `{source: omninav-unified-framework-prospective-exploration-visual, type: supports}` — OmniNav ablations show that multi-task training with captioning/grounding datasets substantially boosts success; SOTA across navigation benchmarks.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Is this bottleneck specific to waypoint-prediction policies or generalizes to action-sequence models?
