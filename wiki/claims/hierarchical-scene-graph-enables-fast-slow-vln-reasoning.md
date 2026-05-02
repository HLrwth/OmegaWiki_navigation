---
title: "Hierarchical multi-modal scene graphs enable fast-slow VLN reasoning with 82% latency reduction"
slug: "hierarchical-scene-graph-enables-fast-slow-vln-reasoning"
tags: [scene-graph, VLN, fast-slow-reasoning, latency, hierarchical]
confidence: 0.80
status: supported
source_papers:
  - fsr-vln-fast-slow-reasoning-vision
date_added: 2026-05-01
---

## Statement

A hierarchical multi-modal scene graph with progressive retrieval enables fast-slow reasoning for VLN: fast feature matching handles most decisions, while slow VLM reasoning is reserved for ambiguous cases. This achieves SOTA retrieval success while reducing response time by 82% vs. VLM-only approaches.

## Evidence

- `{source: fsr-vln-fast-slow-reasoning-vision, type: supports}` — SOTA RSR on 4 indoor datasets; 82% latency reduction on tour videos compared to full VLM-based methods.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Is 82% latency reduction maintained as scene graph size grows with environment scale?
