---
title: "Instruction-to-Instance Grounding"
aliases: ["instruction grounding", "target instance grounding", "language-to-instance grounding"]
tags: [navigation, open-vocabulary, VLM, LLM, semantic-map]
maturity: emerging
key_papers:
  - openmap-visual-language-mapping
  - llm-grounder
  - conceptgraphs-open-vocabulary-3d-scene-graphs
first_introduced: "2023-2025"
date_updated: 2026-05-06
related_concepts:
  - open-vocabulary-perception
  - scene-graph
---

## Definition

Instruction-to-instance grounding is the step of mapping a free-form navigation instruction to a concrete object or region instance in the robot's map.

It is harder than category lookup because instructions often specify function, context, spatial relations, or implied intent: "where should I eat?" should retrieve a dining-area chair or table, not every chair-like object.

## Common pattern

1. Parse the instruction into a precise target description.
2. Retrieve candidate map instances using open-vocabulary visual-language similarity.
3. Use spatial context, nearby objects, or scene-graph relations to disambiguate the intended target.
4. Return a metric target for navigation or manipulation.

## Why it matters

Open-vocabulary maps let a robot query arbitrary text, but raw similarity alone often finds the right category and the wrong instance. Instruction-to-instance grounding is where language pragmatics enters the navigation loop.

## Key papers

- [[openmap-visual-language-mapping]]: Uses an LLM to parse instructions into precise instance descriptions, retrieves top candidates from an open-vocabulary 3D map, then asks the LLM to select among candidates using local spatial context.
- [[llm-grounder]]: Decomposes target-landmark language and grounds subqueries in 3D, emphasizing tool-based open-vocabulary grounding.
- [[conceptgraphs-open-vocabulary-3d-scene-graphs]]: Uses object-centric map nodes and language tags so LLMs can reason over object instances and spatial relations.

## Known limitations

- Candidate quality depends on segmentation, mapping, and feature aggregation.
- LLM selection can be brittle when nearby context is incomplete or mislabeled.
- Many systems evaluate retrieval after full mapping, while closed-loop navigation must ground instructions with partial observations.
