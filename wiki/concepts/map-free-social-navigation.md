---
title: "Map-Free Long-Horizon Social Navigation"
aliases: ["map-free social navigation", "outdoor social navigation from human instructions"]
tags: [social-navigation, outdoor-navigation, VLM, VLA, human-robot-interaction]
maturity: emerging
key_papers:
  - walk-me-long-horizon-social-navigation
date_updated: 2026-05-06
related_concepts:
  - omni-modal-goal-conditioning
  - long-horizon-vln
---

## Definition

Map-free long-horizon social navigation asks a robot to infer a real-world destination from high-level human intent, follow a long outdoor route, and behave safely around people without relying on a pre-built HD metric map.

## Why it matters

Human-assistance robots need goals like "take this package to Building A" or "I want to go for a walk," not just point coordinates. They also need explicit social and safety behavior at crossings, crowds, and ambiguous traffic scenes.

[[walk-me-long-horizon-social-navigation]] uses public map-service POIs and routes for lightweight global context, then combines High-Level VLM reasoning with Low-Level VLA local control.

## Open questions

Reliability depends on public map quality, GPS/localization accuracy, and robust VLM/VLA behavior under rare social scenes. Current evidence is promising but still small-scale.
