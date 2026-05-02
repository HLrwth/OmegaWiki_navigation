---
title: "Map-free keyframe visual memory enables object-goal navigation with 100x faster scene indexing than 3D reconstruction"
slug: "map-free-keyframe-memory-replaces-reconstruction-for-objectnav"
tags: [ObjectNav, map-free, keyframe-memory, VLM, object-localization, efficiency]
confidence: 0.82
status: supported
source_papers:
  - memory-over-maps-3d-object-localization
date_added: 2026-05-01
---

## Statement

Storing posed RGB-D keyframes as visual memory and using VLM re-ranking + on-demand sparse 3D estimation achieves strong zero-shot ObjectNav performance while requiring >100x faster scene indexing and substantially less storage than 3D reconstruction-based approaches.

## Evidence

- `{source: memory-over-maps-3d-object-localization, type: supports}` — >100x speedup in scene indexing; strong performance on multiple ObjectNav benchmarks; no task-specific training.

## Counter-evidence

None recorded yet. Claim is restricted to object-centric navigation; manipulation tasks may still need denser 3D.

## Linked ideas

## Open questions

- Does the efficiency advantage hold for very large environments with thousands of objects?
