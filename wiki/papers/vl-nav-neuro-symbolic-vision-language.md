---
title: "VL-Nav: A Neuro-Symbolic Approach for Reasoning-based Vision-Language Navigation"
slug: vl-nav-neuro-symbolic-vision-language
arxiv: "2502.00931"
venue: "IEEE RA-L"
year: 2026
tags: [VLN, neuro-symbolic, scene-graph, VLM, task-planning, embodied-ai, navigation, robotics]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: [VL-Nav, neuro-symbolic, NeSy planner, 3D scene graph, image memory, heuristic exploration, DARPA TIAMAT]
domain: Robotics
code_url: "https://sairlab.org/vlnav/"
cited_by: []
---

## Problem

Existing navigation methods lack (1) capability to decompose complex abstract instructions, and (2) efficient exploration strategies — leading to aimless wandering or target recognition failures. Pure neural (VLM) or pure symbolic (classical planner) approaches each have limitations; a hybrid neuro-symbolic approach is needed.

## Key idea

VL-Nav: a neuro-symbolic VLN system with two core components: (1) **NeSy task planner** using a symbolic 3D scene graph + image memory to enhance VLM reasoning for task decomposition and replanning; (2) **NeSy exploration system** coupling neural semantic cues with symbolic heuristic function for efficient, non-repetitive information gathering.

## Method

1. **3D Scene Graph**: Symbolic representation of the environment for grounding VLM reasoning.
2. **Image Memory**: Stores visual observations linked to locations for VLM context.
3. **NeSy Task Planner**: VLM neural reasoning guided by 3D scene graph symbolic structure for task decomposition.
4. **NeSy Exploration**: Neural semantic affordance + symbolic heuristic (A*-like) to minimize redundant travel.
5. **DARPA TIAMAT Challenge**: Validated on real robot in challenging navigation tasks.

## Results

- 83.4% SR in indoor environments, 75% SR outdoors on DARPA TIAMAT Challenge
- 86.3% SR in real-world experiments including 483-meter navigation
- Validated in 3D multi-floor scenario with complex instructions

## Limitations

- 3D scene graph must be pre-built or constructed during navigation
- Replanning overhead from LLM inference
- Challenge tasks may not represent full distribution of real-world instructions

## Open questions

- How does the 3D scene graph quality affect neuro-symbolic reasoning?
- Can VL-Nav handle open-vocabulary objects not in the initial scene graph?

## My take

Impressive real-world results on DARPA TIAMAT (83% SR indoor, 75% outdoor). The neuro-symbolic integration is principled: symbolic scene graph grounds VLM reasoning while neural semantic cues guide symbolic exploration. The 483-meter real-world run is a strong practical validation.

## Related

- [[scene-graph]] — symbolic 3D scene graph is the core knowledge representation
- [[scene-graph-memory]] — primary research area
- [[sayplan-grounding-large-language-models-using]] — related 3DSG+LLM planning approach
