---
title: "SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Robot Task Planning"
slug: sayplan-grounding-large-language-models-using
arxiv: "2307.06135"
venue: CoRL
year: 2023
tags: [scene-graph, LLM, task-planning, robotics, grounding, 3D-scene-graph, long-horizon-planning, scalable]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "3843469976bd895851bfa08c8208350745bf649f"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 410
keywords: [SayPlan, 3DSG, LLM grounding, hierarchical scene graph, semantic search, replanning, mobile manipulator]
domain: Robotics
code_url: "http://sayplan.github.io"
cited_by: []
---

## Problem

LLM-based robot planners struggle to scale to large multi-floor, multi-room environments because full environment representation is too large to fit in the LLM context window and planning over hundreds of objects is intractable. Grounding LLM plans in expansive environments with abstract natural language instructions remains a key open challenge.

## Key idea

SayPlan uses **3D scene graph (3DSG) representations** to ground LLMs for scalable large-scale task planning. Key innovations: (1) exploit 3DSG hierarchy to let LLMs do **semantic search** on a compact collapsed graph, retrieving only the task-relevant subgraph; (2) integrate a **classical path planner** to reduce LLM planning horizon; (3) **iterative replanning pipeline** using a scene graph simulator to detect infeasible actions and refine the plan.

## Method

1. **3DSG Representation**: Hierarchical graph (building → floor → room → object) of the robot's environment.
2. **Collapsed Graph + Semantic Search**: Present a simplified high-level graph to LLM; LLM selects relevant subgraph to expand for detailed planning.
3. **Path Planner Integration**: Classical shortest-path planning handles low-level navigation between rooms, reducing LLM planning steps.
4. **Iterative Replanning**: A 3DSG simulator checks plan feasibility and returns failure feedback; LLM replans correcting infeasible actions.
5. **Real Robot Demonstrations**: Validated on mobile manipulator in large-scale environments (up to 3 floors, 36 rooms, 140 assets).

## Results

- Successfully generates long-horizon task plans for abstract natural language instructions in multi-floor environments (3 floors, 36 rooms)
- Iterative replanning corrects infeasible actions without human intervention
- Real robot video demonstrations validate practical deployment

## Limitations

- Requires pre-built 3DSG of the environment
- LLM inference at each replanning step adds latency
- Limited to structured environments with known 3DSG hierarchy

## Open questions

- Can SayPlan work with dynamically updated scene graphs?
- How does performance degrade when 3DSG is built from noisy perception?
- Can online 3DSG construction (like ConceptGraphs) be integrated?

## My take

An influential paper showing how 3DSG hierarchy addresses the scalability bottleneck for LLM task planners. The semantic search + collapsed graph insight is key: it lets LLMs reason about large environments without being overwhelmed by object count. The replanning loop is practical. Highly relevant to scene graph memory research.

## Related

- [[scene-graph]] — 3DSG is the core grounding representation
- [[scene-graph-memory]] — closely related research area
- [[learning-reason-over-scene-graphs-case]] — related earlier work on LLM+scene graph for planning
