---
title: "MapGPT: Map-Guided Prompting with Adaptive Path Planning for Vision-and-Language Navigation"
slug: "chen-et-al-2024-mapgpt"
arxiv: "2401.07314"
venue: "ACL"
year: 2024
tags: [vln, vision-language-navigation, llm, zero-shot, map-guided, gpt4]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "281f345ac786b79623e0c0ad81043a419463d971"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 106
keywords: ["MapGPT", "VLN", "GPT-4", "online linguistic map", "adaptive path planning", "zero-shot", "topological map"]
key_concepts: [topological-map, global-map-reasoning]
related_papers:
  - navgpt-explicit-reasoning-vision-language-navigation
  - think-global-act-local-dual-scale
  - history-aware-multimodal-transformer-vision-language
domain: NLP
code_url: "https://chen-judge.github.io/MapGPT/"
cited_by: []
---

## Problem

Earlier GPT-based zero-shot VLN agents usually reason over local candidate actions. If they realize they explored the wrong branch, they lack a global view of visited and reachable places, so recovery becomes aimless. MapGPT asks whether GPT can do better if the prompt includes a structured topological map of the episode.

## Key idea

MapGPT builds an **online linguistic map**: nodes are places, edges are topological connections, and supplementary information lists unexplored but accessible candidates. GPT is prompted with this map plus a previous plan, then produces both the next action and an updated multi-step plan.

## Method

- **Single-expert prompt system:** unlike NavGPT's multi-expert/two-stage text pipeline, MapGPT uses one navigation expert that can work with GPT-4 on text observations or GPT-4V directly on visual observations.
- **Prompt inputs:** instruction, navigation history, current observation, local action space, online map, and previous planning text.
- **Map representation:** the paper deliberately avoids precise GPS coordinates and instead represents connectivity in natural language, for example "Place 2 is connected with Places 0, 4, 3, 5..."
- **Adaptive path planning:** rather than selecting a single global node, GPT writes a short plan over multiple plausible nodes or sub-goals, updates the plan each step, and can backtrack when a candidate branch fails.
- **Cost note:** on R2R, the two-stage MapGPT system averages 672 input tokens and 115 output tokens per step, compared with NavGPT's 2,465 input tokens and 317 output tokens per step.

## Results

- On **R2R validation unseen**, NavGPT reports NE 6.46, OSR 42, SR 34, SPL 29. MapGPT with GPT-4 reports 6.29/57.6/38.8/25.8; MapGPT with GPT-4V reports 5.63/57.6/43.7/34.8.
- On the sampled **REVERIE validation unseen** subset, NavGPT reports OSR 28.3, SR 19.2, SPL 14.6. MapGPT with GPT-4 reports 42.6/28.4/14.5; GPT-4V reports 36.8/31.6/20.3.
- The R2R prompt ablation shows the effect of topological map plus adaptive planning. For GPT-4, no map/planning gives SR 32.9, while topological map plus adaptive planning gives SR 41.2. For GPT-4V, no map/planning gives SR 42.6, while topological map plus adaptive planning gives SR 47.7 and SPL 38.1.
- Coordinate maps hurt GPT-4V in the ablation: coordinate map SR is 41.2 versus topological map SR 44.9 without adaptive planning, supporting the paper's choice to use connectivity rather than precise metric coordinates.
- On REVERIE, MapGPT backtracks in 49% of cases and successfully corrects an erroneous path in 80% of those; NavGPT backtracks in 18% and corrects 53%.

## Limitations

- The paper explicitly notes that experiments are simulator-only and rely on idealized assumptions.
- There is still a large gap to pretrained/fine-tuned VLN models such as DUET and ScaleVLN on R2R.
- The linguistic map can grow with environment size and may need compression for long real-world runs.
- GPT-4/GPT-4V calls make latency and cost non-trivial for robot deployment.

## Open questions

- Can a noisy robot-built topological map preserve the same benefit without simulator-perfect candidate viewpoints?
- Can map prompting be combined with learned reachability/distance models from the SPTM/ViNG/GNM lineage?
- What is the right compression strategy when the online linguistic map becomes too large for the context window?

## My take

MapGPT is one of the clearer examples of "LLM-as-planner needs a memory substrate." The interesting result for our wiki is not just that maps help; it is that **topological text** helps more than coordinate text for GPT. That lines up with the older topological navigation lineage: connectivity can be the useful abstraction when metric coordinates are brittle or hard for the reasoning module to exploit.

## Related

- [[navgpt-explicit-reasoning-vision-language-navigation]]: MapGPT directly addresses NavGPT's local-action limitation by adding an online topological map and adaptive multi-step plan.
- [[think-global-act-local-dual-scale]]: DUET learns graph-based global/local VLN reasoning with training, while MapGPT exposes a linguistic topological map to GPT in a zero-shot prompting setup.
- [[history-aware-multimodal-transformer-vision-language]]: HAMT learns history-aware representations; MapGPT externalizes history as a textual graph that GPT can inspect and backtrack over.
- [[topological-map]] (concept)
- [[global-map-reasoning]] (concept)
- [[vision-language-navigation]] (topic)
