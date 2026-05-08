---
title: "Diffusion-Based Driving Planning"
aliases: ["Diffusion Planner", "trajectory diffusion for autonomous driving", "classifier-guided diffusion planning"]
tags: [autonomous-driving, diffusion-planning, trajectory-planning, classifier-guidance]
maturity: emerging
key_papers:
  - diffusion-based-planning-autonomous-driving-flexible
first_introduced: "Diffusion-Based Planning for Autonomous Driving with Flexible Guidance, 2025"
date_updated: 2026-05-08
related_concepts: [vision-geometry-action, navigation-world-model, goal-masked-action-diffusion-navigation, 3d-positional-encoding-vlm-planning]
---

## Definition

Diffusion-based driving planning models future driving trajectories as samples from a conditional diffusion model. Instead of regressing one future path, the planner denoises multi-modal candidate trajectories conditioned on the current driving scene, route, map, and agent history.

## Intuition

Driving often has multiple valid futures: yield, pass, slow down, change lanes, or choose different route branches. Diffusion models can represent that multi-modality more naturally than a single regression head. Classifier or energy guidance can then steer samples toward safety, comfort, target speed, or drivable-area constraints at inference time.

## Variants

| Variant | Example | Core difference |
|---|---|---|
| Score-guided trajectory diffusion | [[diffusion-based-planning-autonomous-driving-flexible]] | Denoises joint ego/neighbor trajectories and applies differentiable guidance energies during sampling. |
| Truncated/anchored diffusion | DiffusionDrive-style follow-ups, not yet ingested | Starts from driving-mode anchors and uses fewer denoising steps for real-time planning. |
| Geometry-action diffusion heads | [[zuo-et-al-2026-dvgt]] | Uses dense geometry prediction plus truncated diffusion heads for pose/trajectory. |

## Key papers

- [[diffusion-based-planning-autonomous-driving-flexible]]: ICLR 2025 diffusion planner with joint prediction/planning and flexible classifier guidance.

## Open problems

- How to keep diffusion planning real-time on embedded hardware?
- How to design guidance energies for social, semantic, or rule-specific preferences that are not naturally differentiable?
- How to transfer the guidance pattern to small-robot navigation without HD-map inputs?

## My understanding

This concept is a useful bridge between robot action diffusion and autonomous-driving planning. The common pattern is not just "use diffusion"; it is "sample diverse plausible actions, then guide or select among them with constraints." That pattern could matter for navigation policies that need both multi-modal local behavior and controllable safety preferences.
