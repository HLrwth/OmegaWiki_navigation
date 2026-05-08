---
slug: three-step-nav-hierarchical-global-local
title: Three-Step Nav: Hierarchical Global-Local Planner
arxiv_id: 2604.26946
s2_id: 
year: 2026
venue: AISTATS
importance: 1
status: landmark
maturity: 3
tags: [vln-ce, zero-shot, mllm, global-local-planning, trajectory-verification]
key_concepts:
  - trajectory-level-vln-verification
  - long-horizon-vln
  - vlm-as-brain
related_papers:
  - navgpt-explicit-reasoning-vision-language-navigation
  - chen-et-al-2024-mapgpt
  - think-global-act-local-dual-scale
  - reasonnavi-global-map-reasoning
cited_by: []
---

# Three-Step Nav: Hierarchical Global-Local Planner

## Problem

Three-Step Nav targets zero-shot VLN in Continuous Environments (VLN-CE). In this setting, the agent has egocentric RGB-D/panoramic observations and low-level actions, not a pre-built connectivity graph. The paper argues that MLLM-core planners can reason about instructions and current views, but still drift, stop too early, and lose long-horizon progress because they rely too much on the current observation and textual action history.

The failure mode is not just local perception. A continuous-space agent needs global route structure, local grounding, and a way to audit whether accumulated motion still matches the instruction.

## Key idea

Three-Step Nav is a training-free hierarchical global-local planner built around a frozen MLLM. It uses a three-view protocol:

1. **Look forward:** decompose the instruction into ordered sub-instructions and extract salient global landmarks.
2. **Look now:** ground the active sub-instruction in the current visual observation and select the next waypoint.
3. **Look backward:** audit the completed trajectory against finished sub-instructions and correct drift before advancing or stopping.

The framework adds an adaptive judge with four meta-skills: stay, continue, backtrack, and look-around. These are prompt-level control choices that let the agent pause, proceed, recover to a reliable waypoint, or collect extra neighboring observations under uncertainty.

## Method

In VLN-CE, the agent receives panoramic RGB-D observations and a natural-language instruction, then repeatedly selects low-level actions until it stops. Three-Step Nav wraps this loop with an MLLM planner:

- **Look forward:** before moving, the MLLM segments the instruction at spatial connectives or punctuation, produces atomic sub-instructions, and attaches each to persistent landmarks such as rooms, furniture, or objects.
- **Look now:** at each step, a waypoint prediction module proposes candidate viewpoints from panoramic RGB-D. The MLLM sees the active sub-instruction, candidate viewpoint images/descriptions, and textual movement history, then picks the candidate that best advances the current sub-goal. It also estimates distance to the landmark; if below a threshold, the sub-goal becomes eligible for audit.
- **Look backward:** after a sub-instruction is believed complete, or before stopping, the agent creates a replay of visited viewpoints, landmark mentions, and traveled distances. The MLLM checks whether completed sub-instructions were satisfied in order and decides whether to continue, stay, backtrack, or look around.

No gradient updates or task-specific fine-tuning are used. The reported experiments use the gpt-5-2025-08-07 API as the core MLLM expert, with GPT-4o and GPT-4V tested in an ablation.

## Results

The paper evaluates on selected validation-unseen episodes from R2R-CE and RxR-CE: 100 R2R-CE episodes and 100 English RxR-CE episodes, following the API-efficiency setting of prior zero-shot work.

On R2R-CE val-unseen, Three-Step Nav is the best zero-shot method in the table:

| Zero-shot method | NE | nDTW | OSR | SR | SPL |
|------------------|----|------|-----|----|-----|
| NavGPT-CE | 8.37 | -- | 27 | 16 | 10.20 |
| Open-Nav | 6.70 | 45.79 | 23 | 19 | 16.10 |
| CA-Nav | 7.58 | -- | 48 | 25 | 10.80 |
| SmartWay | 7.01 | -- | 51 | 29 | 22.46 |
| Three-Step Nav | **5.87** | **57.70** | 39 | **34** | **29.12** |

On RxR-CE, it is also strong among zero-shot methods:

| Zero-shot method | NE | nDTW | SR | SPL |
|------------------|----|------|----|-----|
| AO-Planner | 10.75 | 33.1 | **22.4** | 15.1 |
| CA-Nav | 10.37 | 13.5 | 19.0 | 6.0 |
| Three-Step Nav | **9.21** | **45.7** | 22.0 | **16.1** |

Ablations show why the three stages matter. On R2R-CE:

- Full Three-Step Nav: NE 5.87, nDTW 57.70, SR 34.
- Only local view/look-now: NE 6.55, nDTW 54.52, SR 20.
- Without look-backward: NE 6.22, nDTW 55.85, SR 28.

The MLLM expert also matters. GPT-5 gives NE 5.87 / nDTW 57.70 / SR 34, GPT-4o gives 6.70 / 56.42 / 28, and GPT-4V gives 6.94 / 54.10 / 26.

## Limitations

The method assumes access to a powerful MLLM and inherits its cost, latency, and visual/language failure modes. It is prompt-based and does not learn from mistakes over time.

The evaluation is in simulated indoor environments. The paper explicitly notes that transfer to physical robots will need robustness to sensor noise, moving obstacles, and real-world complexity. Extremely long or ambiguous instructions can still challenge the framework, and latency optimization is necessary for real-time robotic deployment.

## My take

Three-Step Nav is a clean representative of a growing zero-shot VLN pattern: use the MLLM as a structured executive, but force it to alternate between global route decomposition, local visual grounding, and trajectory audit. The backward audit is the most important part because it addresses the exact failure that current-view-only CoT planners suffer from: plausible local moves that slowly detach from the route.

It is also a nice conceptual neighbor to DUET-style global/local modeling, but without training a graph transformer. The paper replaces learned global/local architecture with an MLLM prompting protocol and explicit meta-actions.

## Related

- [[navgpt-explicit-reasoning-vision-language-navigation]] is an earlier LLM navigation planner; Three-Step Nav adds explicit global decomposition and trajectory-level look-back auditing.
- [[chen-et-al-2024-mapgpt]] gives an LLM a topological map for global reasoning; Three-Step Nav instead constructs a sub-instruction/landmark route and audits executed history in continuous VLN-CE.
- [[think-global-act-local-dual-scale]] is the supervised dual-scale graph-transformer version of global/local VLN; Three-Step Nav is the zero-shot MLLM prompting version with backtracking and look-around meta-skills.
- [[reasonnavi-global-map-reasoning]] also pushes MLLMs toward more explicit global reasoning, but Three-Step Nav is map-free and relies on sub-instruction planning plus trajectory replay.
