---
title: "Joint geometry and action prediction in a unified model improves autonomous driving"
slug: "joint-geometry-action-prediction-improves-autonomous-driving"
status: weakly_supported
confidence: 0.62
tags: [autonomous-driving, vision-geometry-action, trajectory-planning]
domain: CV
source_papers: ["zuo-et-al-2026-dvgt"]
evidence:
  - source: "zuo-et-al-2026-dvgt"
    type: supports
    strength: moderate
    detail: "DVGT-2 jointly predicts dense pointmaps, relative ego pose, and trajectory, reaching NAVSIM v2 EPDMS 88.9 and DVGT-2-NAVSIM 89.6, with around 260ms per-frame streaming latency."
conditions: "Evaluated on autonomous driving benchmarks with synchronized multi-view cameras and pseudo-depth geometry supervision."
date_proposed: 2026-04-30
date_updated: 2026-05-06
---

## Statement

Joint geometry-action prediction in a unified streaming model improves autonomous driving performance over sequential approaches.

## Evidence summary

DVGT-2 results on NAVSIM, nuScenes, and geometry reconstruction benchmarks support the value of dense geometry-action prediction. The strongest evidence is that the same model predicts pointmaps, ego pose, and trajectory online while maintaining constant memory/latency via a fixed cache.

## Conditions and scope

Limited to autonomous driving with multi-view camera setup.

## Linked ideas

## Open questions

- Does joint geometry-action training generalize to robot navigation?
