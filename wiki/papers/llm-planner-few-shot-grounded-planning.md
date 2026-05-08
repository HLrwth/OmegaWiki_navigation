---
title: "LLM-Planner: Few-Shot Grounded Planning for Embodied Agents with Large Language Models"
slug: "llm-planner-few-shot-grounded-planning"
arxiv: ""
venue: "ICCV"
year: 2023
tags: [LLM, few-shot, embodied-ai, task-planning, grounding, ALFRED]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "8ee45aeb7c97e3346cc62f216f673b91277ac718"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 685
keywords: [LLM-Planner, few-shot planning, embodied agent, grounding, ALFRED, LLM]
domain: Robotics
code_url: "https://dki-lab.github.io/LLM-Planner/"
cited_by: []
---

## Problem

Existing embodied task-completion agents require large amounts of labeled trajectory data per task, making development of versatile agents costly and limiting ability to learn new tasks quickly.

## Key idea

LLM-Planner: use an LLM as a zero-shot/few-shot planner with physical grounding to generate step-by-step action plans for embodied agents. Physical grounding allows the LLM to update plans dynamically based on what the agent observes in the environment (e.g., "I can't find X, but I see Y").

## Method

At each planning step: (1) LLM generates a high-level action plan from the instruction and few-shot examples; (2) agent executes actions; (3) if execution fails, the agent feeds environmental observations back to the LLM for replanning. Physical grounding: current scene observations are appended to the LLM prompt for plan correction. Evaluated on ALFRED with <0.5% of training data.

## Results

With <0.5% of paired training data, LLM-Planner achieves competitive task success rates with baselines trained on the full dataset. Standard methods achieve near-zero performance under the same few-shot regime.

## Limitations

LLM plans are still prone to hallucination and physically infeasible steps in complex environments. Replanning requires multiple LLM calls. Evaluation limited to ALFRED indoor task simulation.

## Open questions

- Can LLM-Planner generalize to real robot tasks beyond ALFRED?
- How does dynamic replanning interact with partially observable environments?

## My take

A clean demonstration that LLMs can be effective few-shot planners for embodied agents when combined with simple environmental grounding for plan correction. The replanning loop is a key practical contribution.

## Related

- [[llm-skill-affordance-grounding]]
- [[vision-language-navigation]]

## Claims

- supports: [[llm-few-shot-planning-competitive-with-full-supervision]]
