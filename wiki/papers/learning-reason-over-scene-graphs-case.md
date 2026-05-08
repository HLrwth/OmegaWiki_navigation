---
title: "Learning to Reason over Scene Graphs: A Case Study of Finetuning GPT-2 into a Robot Language Model for Grounded Task Planning"
slug: learning-reason-over-scene-graphs-case
arxiv: "2305.07716"
venue: "Frontiers in Robotics and AI"
year: 2023
tags: [scene-graph, LLM, task-planning, robotics, grounding, GPT-2, embodied-ai]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "ac47bd3b512301371fc87c68416befce6589912e"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 44
keywords: [GPT-2, scene graph, long-horizon planning, ALFRED, robot language model, neuro-symbolic planning]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Long-horizon task planning for robots requires decomposing high-level human requests into executable sequences of subgoals. LLMs have rich commonsense knowledge but lack grounding to the specific robot's environment. Classical planners require full domain specification. The challenge is how to ground LLM knowledge to the current scene state.

## Key idea

Fine-tune GPT-2 on scene graph representations of the environment, linearized as sequences that preserve graph structure and semantic relations. The fine-tuned model learns to translate human task requests into robot subgoal sequences conditioned on the current scene graph, enabling grounded long-horizon planning.

## Method

1. **Scene Graph Linearization**: Convert scene graph (objects, relations, states) into a structured text sequence suitable for LLM input.
2. **GPT-2 Fine-tuning**: Fine-tune GPT-2 on (scene-graph, task-request → subgoal-plan) pairs from the ALFRED benchmark.
3. **Planner Integration**: Generated subgoal specifications are passed to a symbolic planner for execution.
4. Evaluate on ALFRED benchmark tasks comparing against classical planning baselines.

## Results

- GPT-2 fine-tuned with scene graph grounding outperforms non-grounded baselines on ALFRED task planning
- Demonstrates that smaller LLMs (GPT-2, not GPT-3/4) can be effective for robotics when grounded to domain
- Highlights promising potential for neuro-symbolic planning combining LLM reasoning with symbolic execution

## Limitations

- Uses GPT-2 (small model); modern LLMs are vastly more capable
- ALFRED is a simulation benchmark; real-world robot deployment not validated
- Scene graph must be pre-built from perception; perception errors propagate to planning errors
- Subgoal success still depends on planner and low-level controller quality

## Open questions

- How does this approach scale with larger LLMs and more complex environments?
- How to handle dynamic scene changes during task execution?
- Can scene graph grounding improve zero-shot planning with LLMs?

## My take

Interesting early work on combining scene graphs with LLMs for robot planning. The core insight — linearize scene graph structure into LLM input — remains relevant. The approach predates the prompt engineering wave and shows fine-tuning as an alternative. Limited by GPT-2's capabilities; the ideas transfer naturally to modern LLMs.

## Related

- [[scene-graph]] — core representation used for grounding LLM input
- [[scene-graph-memory]] — related research topic
