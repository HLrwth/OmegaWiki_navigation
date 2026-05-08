---
title: "LLM Skill Affordance Grounding"
aliases: ["skill affordance", "SayCan grounding", "language-affordance grounding", "LLM affordance"]
tags: [LLM, robot-planning, affordance, embodied-ai, grounding, skill]
maturity: stable
key_papers:
  - say-grounding-language-robotic-affordances
  - llm-grounder
first_introduced: "Ahn et al. 2022 (SayCan, CoRL)"
date_updated: 2026-05-01
related_concepts:
  - topological-map
  - open-vocabulary-perception
---

## Definition

LLM skill affordance grounding combines an LLM's semantic task knowledge (which skill is appropriate for the instruction) with a learned affordance function (which skill is likely to succeed from the current state). The LLM is constrained to propose only physically executable actions, bridging the gap between language semantics and robot capability.

## Intuition

The LLM says "what should be done" (high-level semantic task planning); the affordance value function says "what can be done" (physical feasibility). Multiplying both scores selects actions that are both semantically appropriate and physically executable.

## Formal notation

Action score = P(skill | instruction, history) × P(success | state, skill)

## Variants

- **SayCan** (Ahn et al.): product of LLM logprob and RL value function
- **Inner Monologue** (Huang et al.): natural language environmental feedback injected back into LLM
- **Code-as-policies** (Liang et al.): LLM writes code that queries affordance APIs
- **LLM-Grounder** (Yang et al.): LLM decomposes compositional 3D grounding queries and calls target/landmark finder tools rather than robot action skills

## Known limitations

- Requires a predefined, closed skill library
- Value functions must be trained per-skill per-environment
- No closed-loop correction when a skill fails mid-execution

## Open problems

- Online skill library expansion
- Open-vocabulary affordance estimation from VLMs
- Cross-environment generalization without retraining value functions

## Key papers

- [[say-grounding-language-robotic-affordances]]
