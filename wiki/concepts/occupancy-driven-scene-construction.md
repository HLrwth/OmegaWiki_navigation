---
title: "Occupancy-Driven Scene Construction"
aliases: ["semantic occupancy scene construction", "occupancy-driven simulation"]
tags: [simulation, occupancy-prediction, embodied-ai, dataset-generation]
maturity: emerging
key_papers:
  - world2minecraft-occupancy-driven-scene-construction
first_introduced: "2026"
date_updated: 2026-05-06
related_concepts:
  - long-horizon-vln
---

## Definition

Occupancy-driven scene construction converts semantic occupancy predictions into editable simulated environments. Instead of reconstructing only visual appearance, it preserves a voxel-level semantic structure that can be mapped to physical objects, blocks, or templates.

## Why it matters

Embodied agents need environments that are not only visually realistic, but also interactive, editable, and taskable. Semantic occupancy is a useful intermediate representation because it can be fused across views, edited, and converted into simulator objects.

## Key paper

- [[world2minecraft-occupancy-driven-scene-construction]]: Converts real-world indoor scenes to Minecraft through semantic occupancy prediction, builds MinecraftVLN, and introduces MinecraftOcc for occupancy generalization.

## Known limitations

The quality ceiling is set by the occupancy predictor and object-template library. Manual refinement may still be needed before scenes are navigable or visually faithful enough for downstream tasks.
