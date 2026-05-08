---
title: "GC-VLN: Instruction as Graph Constraints for Training-free Vision-and-Language Navigation"
slug: "gc-vln-instruction-graph-constraints-training"
arxiv: "2509.10454"
venue: "arXiv"
year: 2025
tags: [VLN, zero-shot, graph-constraints, training-free, continuous-environments, spatial-reasoning]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "ad3d2d5036724a642974ef8eec74410914b1a921"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 3
keywords: [GC-VLN, graph constraints, training-free, VLN, zero-shot, continuous environment, spatial constraint]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Existing zero-shot VLN methods are designed for discrete (Matterport3D) environments or require unsupervised simulator training — both make real-world deployment difficult. A truly training-free approach for continuous environments is needed.

## Key idea

GC-VLN: decompose VLN instructions into a directed acyclic graph of spatial constraints (waypoint nodes, object nodes, spatial relationship edges). A constraint solver determines waypoint positions satisfying all constraints, yielding a navigation path. A backtracking mechanism handles no-solution or ambiguous cases. No training, no simulator fine-tuning.

## Method

Spatial constraint library: covers all spatial relation types in VLN instructions (near, pass, turn, straight, etc.). Instruction decomposition via LLM into a DAG. Constraint solver (constraint propagation/search) determines navigation path. Navigation tree with backtracking for ambiguous cases. Real-world experiments conducted on new environments and instruction sets.

## Results

Significant improvements in SR and navigation efficiency over SOTA zero-shot VLN methods on standard benchmarks. Successful real-world generalization to new environments and instruction sets.

## Limitations

Constraint solving may fail or be underdetermined for highly ambiguous instructions. Library must cover all spatial relation types mentioned in test instructions. Performance depends on VLM quality for object and relation grounding.

## Open questions

- How does GC-VLN handle novel spatial relation types not in the constraint library?
- Can the constraint framework be extended to long-horizon instructions with >10 waypoints?

## My take

A principled neurosymbolic approach to zero-shot VLN: decompose language to constraints, then solve. Avoids the fragility of direct LLM navigation by using a constraint solver for spatial reasoning. Applicable to real continuous environments without simulator training.

## Related

- [[vision-language-navigation]]
- [[scene-graph]]
- [[zero-shot-navigation]]
- [[unigoal-towards-universal-zero-shot-goal]] — direct predecessor from same group; GC-VLN extends UniGoal's graph-based zero-shot navigation from goal-oriented to instruction-following VLN
- [[sg-nav-online-3d-scene-graph]] — earlier paper in the same group's lineage

## Claims

- supports: [[constraint-driven-navigation-outperforms-zero-shot-vln]]
