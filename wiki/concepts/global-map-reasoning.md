---
title: "Global Map Reasoning"
aliases: ["map-first navigation", "reason-then-act navigation", "MLLM map reasoning"]
tags: [navigation, MLLM, planning, zero-shot, map]
maturity: emerging
key_papers:
  - chen-et-al-2024-mapgpt
  - reasonnavi-global-map-reasoning
date_updated: 2026-05-06
related_concepts:
  - topological-map
  - omni-modal-goal-conditioning
  - open-vocabulary-perception
---

## Definition

Global map reasoning uses a topological, top-down, or floor-plan-like map as the high-level reasoning substrate. A foundation model selects a goal region, candidate waypoint, or exploration branch from the map, while a lower-level navigation module executes motion.

## Why it matters

Reactive frontier exploration can be inefficient when global map information is available. The map provides global foresight, but MLLMs are unreliable at direct coordinate regression.

[[chen-et-al-2024-mapgpt]] uses a linguistic topological map in the prompt so GPT can reason over visited places, unexplored branches, and backtracking plans without relying on metric coordinates.

[[reasonnavi-global-map-reasoning]] resolves this by converting the map into discrete room and node choices, letting the MLLM reason over annotated visual options instead of continuous coordinates.

## Open questions

This paradigm depends on map availability, localization, and robust conversion from map reasoning to executable waypoints. It is powerful when a map exists, but it is not a replacement for exploration in unknown environments.
