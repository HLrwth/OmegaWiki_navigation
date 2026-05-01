---
title: "Constraint-driven instruction decomposition outperforms direct LLM reasoning for zero-shot VLN"
slug: "constraint-driven-navigation-outperforms-zero-shot-vln"
tags: [VLN, zero-shot, constraint-solving, graph, training-free]
confidence: 0.76
status: supported
source_papers:
  - gc-vln-instruction-graph-constraints-training
date_added: 2026-05-01
---

## Statement

Decomposing VLN instructions into a directed acyclic graph of spatial constraints and solving them with a constraint solver achieves significantly better success rate and navigation efficiency than state-of-the-art zero-shot VLN methods, in both simulated and real-world continuous environments.

## Evidence

- `{source: gc-vln-instruction-graph-constraints-training, type: supports}` — GC-VLN shows significant SR and efficiency improvements over SOTA zero-shot methods on standard benchmarks, with real-world generalization.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does the advantage hold when instruction language is more diverse than benchmark language?
