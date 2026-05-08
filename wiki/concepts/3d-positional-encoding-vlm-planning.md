---
title: "3D Positional Encoding for VLM Planning"
aliases: ["spatial PE", "coordinate PE", "3D PE", "spatial-aware VLM planning"]
tags: [vlm, autonomous-driving, spatial-reasoning, trajectory-planning]
maturity: emerging
key_papers: ["li-et-al-2025-spacedrive"]
first_introduced: "2025"
date_updated: 2026-05-06
related_concepts: ["vision-geometry-action", "topological-map"]
---

## Definition

3D positional encoding for VLM planning represents metric coordinates as continuous spatial embeddings instead of textual digit tokens. The same embedding can be used for visual patches, coordinate mentions in prompts, historical ego states, and decoded trajectory waypoints.

## Intuition

Language models are not naturally precise calculators over coordinate strings. A spatial PE gives the model a geometry-shaped representation, while a regression decoder handles continuous output more directly than next-token classification.

## Key papers

- [[li-et-al-2025-spacedrive]]

## My understanding

This concept sits between metric planning and language reasoning. It keeps the flexibility of a VLM but gives coordinates an interface closer to the underlying control problem.
