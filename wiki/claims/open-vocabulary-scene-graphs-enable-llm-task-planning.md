---
title: "Open-vocabulary 3D scene graphs enable language-queryable spatial reasoning for robot task planning without task-specific training"
slug: "open-vocabulary-scene-graphs-enable-llm-task-planning"
tags: [scene-graph, open-vocabulary, LLM, robot-planning, spatial-reasoning]
confidence: 0.85
status: supported
source_papers:
  - conceptgraphs-open-vocabulary-3d-scene-graphs
date_added: 2026-05-01
---

## Statement

3D scene graphs annotated with open-vocabulary language tags (via VLMs/LLMs) can be queried in natural language using LLMs to support complex spatial reasoning and task planning on real robots — without any training or fine-tuning on the target environment.

## Evidence

- `{source: conceptgraphs-open-vocabulary-3d-scene-graphs, type: supports}` — ConceptGraphs completes navigation, manipulation, localization, and map-update tasks on multiple real robot platforms using zero-shot LLM querying of the scene graph.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does this approach degrade significantly in very large (100+ object) scenes?
- How do language query errors from LLMs propagate to task failure?
