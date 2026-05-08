---
title: "Do As I Can, Not As I Say: Grounding Language in Robotic Affordances"
slug: "say-grounding-language-robotic-affordances"
arxiv: "2204.01691"
venue: "CoRL"
year: 2022
tags: [LLM, robot-planning, affordance, embodied-ai, skill-grounding, long-horizon-planning]
importance: 5
date_added: 2026-05-01
source_type: tex
s2_id: "cb5e3f085caefd1f3d5e08637ab55d39e61234fc"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 3032
keywords: [SayCan, LLM planning, affordance, value function, robot, grounding, skill]
domain: Robotics
code_url: "https://say-can.github.io"
cited_by: []
---

## Problem

LLMs encode rich semantic knowledge but lack physical grounding — they cannot assess whether proposed actions are physically feasible in the current environment for a specific robot embodiment. This leads to plans that are semantically plausible but physically impossible.

## Key idea

SayCan: combine LLM task-level planning (Say) with pretrained skill affordance functions (Can). The LLM scores how much each skill contributes to the high-level instruction, while RL-trained value functions score how likely each skill is to succeed from the current state. Multiplying both scores selects feasible, contextually appropriate actions.

## Method

Pretrained skill library: a set of skills each with a language description and a learned value function (from offline RL). At each planning step, the LLM scores p(skill | instruction, history) and the value function scores p(success | state, skill). Product selects the executed skill. Process repeats until "done" is selected. Evaluated on 101 real-world tasks with a mobile kitchen robot (zero-shot).

## Results

SayCan completes long-horizon instructions with ~85% success rate. Grounding via affordances nearly doubles performance over non-grounded LLM baseline. Performance scales with LLM size. Produces interpretable plans expressed as language sequences.

## Limitations

Requires a predefined skill library — cannot execute skills outside this set. Skills must have associated language descriptions and trained value functions. Evaluation in a single real kitchen; generalization across environments untested. No closed-loop replanning on failure of individual skills.

## Open questions

- Can the skill library be extended online without retraining value functions?
- How does SayCan behave in environments very different from the training kitchen?
- Can vision-language models replace or augment the affordance value functions?

## My take

SayCan is a landmark in LLM-grounded robot planning — the core insight (LLM says what, affordance says can) is simple, elegant, and physically grounded. The product-of-scores formulation is a clean Bayesian factorization. Highly influential for subsequent work on LLM-as-planner robotics systems.

## Related

- [[vision-language-navigation]]
- [[llm-skill-affordance-grounding]]
- [[zero-shot-navigation]]

## Claims

- supports: [[llm-affordance-grounding-enables-long-horizon-planning]]
- supports: [[llm-performance-scales-robot-task-success]]
