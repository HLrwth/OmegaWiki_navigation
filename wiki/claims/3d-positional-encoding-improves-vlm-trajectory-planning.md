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
    detail: "SpaceDrive+ reports nuScenes Avg L2 0.32, collision 0.23%, intersection 1.27%, and Bench2Drive Driving Score 78.02 / Success Rate 55.11 using 3D PE plus coordinate regression."
conditions: "Autonomous driving with multi-view depth estimation and camera calibration available; no explicit uncertainty handling or temporal memory in the reported model."
date_proposed: 2026-04-30
date_updated: 2026-05-06
---

## Statement

Using 3D positional encodings instead of textual digit tokens significantly improves VLM trajectory planning accuracy for autonomous driving.

## Evidence summary

SpaceDrive+ achieves SOTA open-loop performance among the paper's VLM-based baselines on nuScenes and second-best VLM-based closed-loop performance on Bench2Drive. The ablation shows that adding visual/text PE and ego-history PE steadily improves L2, collision, and intersection metrics.

## Conditions and scope

Evaluated on autonomous driving benchmarks. Generalization to robot navigation untested.

## Linked ideas

## Open questions

- Does 3D PE encoding also help in indoor navigation or manipulation?
