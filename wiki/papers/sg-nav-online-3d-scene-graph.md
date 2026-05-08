---
title: "SG-Nav: Online 3D Scene Graph Prompting for LLM-based Zero-shot Object Navigation"
slug: sg-nav-online-3d-scene-graph
arxiv: "2410.08189"
venue: NeurIPS
year: 2024
tags: [scene-graph, zero-shot-navigation, object-navigation, LLM, chain-of-thought, 3D-scene-graph, embodied-ai]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "a497b668dce81d6850af1371fdaf6a4a03eafb06"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 122
keywords: [SG-Nav, online 3DSG, LLM prompting, hierarchical chain-of-thought, re-perception, zero-shot object navigation, MP3D]
domain: Robotics
code_url: "https://bagh2178.github.io/SG-Nav/"
cited_by:
  - unigoal-towards-universal-zero-shot-goal
---

## Problem

Zero-shot object navigation methods that prompt LLMs with plain text of nearby objects lack sufficient scene context for in-depth reasoning. Richer scene representation is needed to exploit LLM reasoning capabilities for accurate object goal navigation.

## Key idea

SG-Nav represents the observed scene as an **online 3D scene graph** with object-group-room hierarchy. A **hierarchical chain-of-thought (CoT) prompt** guides LLM to reason about goal object location by traversing graph nodes and edges. A **re-perception mechanism** corrects perception errors using scene graph structure. First zero-shot method to exceed supervised navigation methods on MP3D.

## Method

1. **Online 3DSG Construction**: Incrementally build hierarchical scene graph (object → group → room) from RGB-D observations.
2. **Hierarchical CoT Prompting**: Prompt LLM to traverse graph level-by-level for goal location reasoning.
3. **Re-Perception Mechanism**: When navigation confidence is low, use scene graph context to revisit uncertain perceptions and correct errors.
4. **Zero-shot Navigation**: No task-specific training; uses LLM reasoning over online scene graph for navigation decisions.

## Results

- Surpasses previous zero-shot SOTA by more than 10% Success Rate on all three benchmarks (MP3D, HM3D, RoboTHOR)
- First zero-shot method to exceed supervised object navigation methods on challenging MP3D benchmark
- Explainable decision process via hierarchical CoT

## Limitations

- Online 3DSG construction adds computation overhead during navigation
- Re-perception mechanism requires additional navigation steps
- Performance depends on LLM's spatial reasoning quality

## Open questions

- Can SG-Nav work with open-vocabulary queries beyond object categories?
- How does performance change with different LLMs (smaller vs. larger)?

## My take

Strong result: first zero-shot method to beat supervised baselines on MP3D is a significant milestone. The hierarchical CoT + online scene graph combination is a principled approach. The re-perception mechanism is practical for error recovery. An important paper for scene graph + LLM navigation research.

## Related

- [[scene-graph]] — online 3DSG is the core representation
- [[scene-graph-memory]] — primary research topic
- [[zero-shot-navigation]] — primary task domain
- [[object-goal-navigation]] — navigation task
- [[hierarchical-open-vocabulary-3d-scene-graphs]] — related hierarchical 3DSG approach
- [[unigoal-towards-universal-zero-shot-goal]] — direct successor from same group; UniGoal generalizes SG-Nav from ObjectNav to universal goal-oriented navigation
