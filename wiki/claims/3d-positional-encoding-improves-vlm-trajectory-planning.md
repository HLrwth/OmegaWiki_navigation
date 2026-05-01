---
title: "3D positional encodings improve VLM trajectory planning accuracy over textual digit tokens"
slug: "3d-positional-encoding-improves-vlm-trajectory-planning"
status: weakly_supported
confidence: 0.68
tags: [autonomous-driving, spatial-reasoning, vlm, 3d-positional-encoding]
domain: CV
source_papers: ["li-et-al-2025-spacedrive"]
evidence:
  - source: "li-et-al-2025-spacedrive"
    type: supports
    strength: moderate
    detail: "SpaceDrive achieves SOTA open-loop on nuScenes and 78.02 DS on Bench2Drive using 3D PE instead of digit tokens."
conditions: "Autonomous driving with multi-view depth estimation available."
date_proposed: 2026-04-30
date_updated: 2026-04-30
---

## Statement

Using 3D positional encodings instead of textual digit tokens significantly improves VLM trajectory planning accuracy for autonomous driving.

## Evidence summary

SpaceDrive with 3D PE achieves SOTA on nuScenes open-loop and competitive Bench2Drive closed-loop results.

## Conditions and scope

Evaluated on autonomous driving benchmarks. Generalization to robot navigation untested.

## Linked ideas

## Open questions

- Does 3D PE encoding also help in indoor navigation or manipulation?
