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
    detail: "DVGT-2 achieves SOTA on nuScenes open-loop and competitive Bench2Drive closed-loop performance by jointly predicting geometry and trajectory."
conditions: "Evaluated on autonomous driving benchmarks with multi-view cameras."
date_proposed: 2026-04-30
date_updated: 2026-04-30
---

## Statement

Joint geometry-action prediction in a unified streaming model improves autonomous driving performance over sequential approaches.

## Evidence summary

DVGT-2 results on nuScenes and Bench2Drive demonstrate benefits of unified VGA prediction.

## Conditions and scope

Limited to autonomous driving with multi-view camera setup.

## Linked ideas

## Open questions

- Does joint geometry-action training generalize to robot navigation?
