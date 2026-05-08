---
title: "TASKOGRAPHY: Evaluating robot task planning over large 3D scene graphs"
slug: taskography-evaluating-robot-task-planning-over
arxiv: ""
venue: CoRL
year: 2022
tags: [scene-graph, task-planning, robotics, benchmark, 3D-scene-graph, classical-planning, learning-based-planning]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "f32d6119b8d8f86249f96937a683ec8f37e5cce5"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 108
keywords: [TASKOGRAPHY, 3DSG, task planning, SCRUB, SEEK, graph sparsification, robot planning benchmark]
domain: Robotics
code_url: "https://taskography.github.io"
cited_by: []
---

## Problem

3D scene graphs (3DSGs) unify symbolic, topological, and metric representations, but real-world 3DSGs contain hundreds of objects—making direct task planning impractical. Neither classical nor learning-based planners can handle full 3DSG complexity in real time. Systematic evaluation of planning over 3DSGs is missing.

## Key idea

TASKOGRAPHY: the first large-scale robotic task planning benchmark over 3DSGs. Two key contributions: **SCRUB** (task-conditioned 3DSG sparsification enabling classical planners to plan efficiently) and **SEEK** (a procedure enabling learning-based planners to exploit 3DSG hierarchies, reducing replanning queries by 10x).

## Method

1. **TASKOGRAPHY Benchmark**: Task planning problems over 3DSGs with varying sizes and complexities.
2. **SCRUB**: Task-conditioned graph sparsification — prune irrelevant nodes/edges based on the current task, leaving only task-relevant subgraph.
3. **SEEK**: Guides learning-based planners to exploit 3DSG hierarchical structure (room → object) for better planning efficiency.
4. Compare classical planning (PDDL-based) vs. learning-based planners before/after SCRUB and SEEK.

## Results

- Classical planners with SCRUB match or surpass state-of-the-art learning-based planners
- SEEK reduces replanning queries by an order of magnitude for learning-based planners
- Demonstrates that 3DSG sparsification and structural exploitation are critical for practical planning

## Limitations

- Symbolic planning; does not address visual perception or scene graph construction
- Benchmark focuses on simulated indoor environments; real-world 3DSG construction not evaluated
- Task specification must be provided externally (no natural language interface)

## Open questions

- How does SCRUB interact with LLM-based task planners like SayPlan?
- Can sparsification be done on the fly for dynamic environments?

## My take

An important benchmark paper for 3DSG-based planning. SCRUB is a practical contribution — showing that sparsification enables classical planners to be competitive with learned ones. SEEK is also useful for improving learning-based planner efficiency. Good complement to SayPlan.

## Related

- [[scene-graph]] — 3DSG is the core representation being planned over
- [[scene-graph-memory]] — related research area
