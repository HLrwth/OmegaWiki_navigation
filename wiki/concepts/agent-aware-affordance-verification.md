---
title: "Agent-Aware Affordance Verification"
aliases: ["embodiment-aware affordance checking", "functional feasibility verification"]
tags: [affordance, embodied-ai, 3d-scenes, geometric-reasoning]
maturity: emerging
key_papers:
  - sceneteract-agentic-affordances
first_introduced: "2026"
date_updated: 2026-05-06
related_concepts:
  - scene-graph
  - open-vocabulary-perception
---

## Definition

Agent-aware affordance verification checks whether a 3D scene supports a target activity for a particular embodied agent, not just whether the scene looks plausible.

The key idea is that affordance depends on body constraints such as clearance width, eye height, reach radius, and locomotion mode.

## Key paper

- [[sceneteract-agentic-affordances]]: Decomposes high-level activities into atomic actions and verifies navigability, reachability, interactability, clearance, and visibility with explicit 3D geometry checks.

## Why it matters

Many synthetic scenes pass visual or semantic metrics while failing basic interaction constraints. Embodied evaluation needs to test whether a robot, child, adult, or wheelchair user can actually execute the activity.

## Known limitations

Current methods mostly handle static scenes and require substantial 3D preprocessing and geometry tooling.
