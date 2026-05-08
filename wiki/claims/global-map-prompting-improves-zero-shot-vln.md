---
title: "Providing GPT-4 with a structured online map significantly improves zero-shot VLN performance"
slug: "global-map-prompting-improves-zero-shot-vln"
status: weakly_supported
confidence: 0.72
tags: [vln, zero-shot, llm, map-guided]
domain: NLP
source_papers: ["chen-et-al-2024-mapgpt"]
evidence:
  - source: "chen-et-al-2024-mapgpt"
    type: supports
    strength: moderate
    detail: "MapGPT improves over NavGPT from R2R SR 34 to 38.8 with GPT-4 and 43.7 with GPT-4V; on REVERIE it improves from SR 19.2 to 28.4 with GPT-4 and 31.6 with GPT-4V."
conditions: "Zero-shot setting in simulated VLN environments (R2R, REVERIE)."
date_proposed: 2026-04-30
date_updated: 2026-05-06
---

## Statement

Providing GPT-4 with a structured online linguistic map enables global spatial reasoning and significantly improves zero-shot VLN performance.

## Evidence summary

MapGPT results on R2R and REVERIE show that adding a linguistic topological map and adaptive planning improves zero-shot GPT navigation over NavGPT. Its ablation also shows that coordinate maps are worse than topological maps for GPT-4V in this setup.

## Conditions and scope

Zero-shot setting; gap to fine-tuned methods remains. Evaluated in R2R and REVERIE only.

## Linked ideas

## Open questions

- Can this approach generalize to real-world noisy environments?
