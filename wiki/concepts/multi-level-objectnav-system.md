---
slug: multi-level-objectnav-system
name: "Multi-Level ObjectNav System"
aliases: [hierarchical ObjectNav system, system-level ObjectNav, room-level ObjectNav]
maturity: emerging
part_of:
  - scene-graph
  - topological-map
key_papers:
  - sysnav-multi-level-cooperation
tags: [objectnav, hierarchical-planning, vlm, real-robot]
---

## Overview

A multi-level ObjectNav system decomposes semantic object search into explicit layers: high-level semantic reasoning, mid-level exploration/routing, and low-level embodiment-specific control. The key design choice is to use VLMs where semantic commonsense matters, while leaving coverage planning and locomotion to classical or robot-specific modules.

## Why it matters

This pattern is a counterpoint to end-to-end cross-embodiment navigation. Instead of training one universal policy for every body, it defines clean boundaries between the semantic search layer and the base autonomy layer. That makes the same object-search logic easier to deploy on wheeled, quadruped, and humanoid robots.

## Key paper

- [[sysnav-multi-level-cooperation]]: builds a room-viewpoint-object scene representation, queries a VLM for room-level early-stop and room-query decisions, uses classical in-room exploration, and delegates waypoint following to each robot platform.

## Open questions

The main open question is how much of the modular stack can be learned or simplified without losing the robustness that comes from explicit mapping, room decomposition, and base autonomy.
