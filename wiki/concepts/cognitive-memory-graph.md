---
title: "Cognitive Memory Graph"
aliases: ["CMG", "visual-anchor object memory graph"]
tags: [memory, scene-graph, VLM, navigation, open-vocabulary]
maturity: emerging
key_papers:
  - deployable-embodied-vln-system
related_concepts:
  - scene-graph
  - variable-length-episode-memory
  - open-vocabulary-perception
date_updated: 2026-05-06
---

## Definition

A cognitive memory graph stores navigation memory as a bipartite graph between visual anchors and object nodes. Visual anchors preserve selected raw image evidence, while object nodes provide compact semantic/geometric indexing.

## Why it matters

Pure scene graphs can discard visual context that VLMs need, while raw episode memory grows too large. A cognitive memory graph keeps enough visual evidence for VLM reasoning while remaining structured and queryable.

## Key paper

- [[deployable-embodied-vln-system]]: HiCo-Nav constructs a CMG online, optimizes visual-anchor coverage, decomposes it into subgraphs for asynchronous VLM reasoning, and uses it to score frontiers.

## Known limitations

The current formulation is still tied to 2D exploration maps in HiCo-Nav, so cross-floor and full 3D navigation remain open problems.
