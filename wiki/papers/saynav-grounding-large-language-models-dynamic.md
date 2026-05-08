---
title: "SayNav: Grounding Large Language Models for Dynamic Planning to Navigation in New Environments"
slug: saynav-grounding-large-language-models-dynamic
arxiv: ""
venue: AAAI
year: 2024
tags: [LLM, scene-graph, navigation, task-planning, multi-object-navigation, grounding, embodied-ai]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "5a9d4bcffa9989cac4139b2844358884ae023e8d"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 102
keywords: [SayNav, LLM, scene graph, dynamic planning, MultiON, multi-object navigation, ProcTHOR]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Complex navigation tasks in large unknown environments (e.g., finding multiple objects in sequence) require both semantic commonsense reasoning and dynamic planning that adapts to newly discovered information. LLMs can provide commonsense but lack grounding to the current environment state; fixed planners cannot adapt dynamically.

## Key idea

SayNav incrementally builds a **3D scene graph of the explored environment** as LLM input, enabling generation of contextually appropriate, grounded high-level navigation plans. LLM generates step-by-step plans dynamically, with each step executed as a point-goal sub-task by a pre-trained low-level planner. Plans are continuously refined as new areas are explored.

## Method

1. **Incremental 3D Scene Graph**: Build scene graph from RGB-D observations as the agent explores; add new rooms, objects, and relations as discovered.
2. **LLM-based Plan Generation**: Feed current scene graph to LLM to generate next high-level navigation step.
3. **Low-level Planner**: Treat each LLM-generated step as a point-goal navigation sub-task for a pre-trained planner.
4. **Dynamic Refinement**: Re-query LLM after each step with updated scene graph to adapt future plans.
5. **MultiON Benchmark**: Evaluate on multi-object navigation task with ProcTHOR large photo-realistic environments.

## Results

- State-of-the-art on MultiON benchmark
- Outperforms an oracle baseline with strong ground-truth assumptions by more than 8%
- Demonstrates effective LLM-guided dynamic navigation in large environments

## Limitations

- Requires LLM inference at each planning step (computational overhead)
- Scene graph construction dependent on visual perception quality
- No explicit mechanism for handling object state changes (e.g., opened drawers)

## Open questions

- How does SayNav scale to environments with more diverse object interactions?
- Can scene graph quality be improved with uncertainty estimation?

## My take

Solid demonstration of incremental scene graph + LLM for dynamic multi-object navigation. The point-goal decomposition is practical. Outperforming an oracle baseline by 8% is a strong result that suggests the LLM's commonsense planning adds value beyond just having ground truth object positions. Related to SayPlan but in the navigation (rather than manipulation) domain.

## Related

- [[scene-graph]] — incrementally built scene graph used for LLM grounding
- [[scene-graph-memory]] — core research area
- [[sayplan-grounding-large-language-models-using]] — closely related approach in robot task planning
