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
    detail: "MapGPT achieves ~10% SR improvement on R2R and ~12% on REVERIE over prior zero-shot methods by providing GPT-4 with an online linguistic map."
conditions: "Zero-shot setting in simulated VLN environments (R2R, REVERIE)."
date_proposed: 2026-04-30
date_updated: 2026-04-30
---

## Statement

Providing GPT-4 with a structured online linguistic map enables global spatial reasoning and significantly improves zero-shot VLN performance.

## Evidence summary

MapGPT results on R2R and REVERIE benchmarks show 10-12% SR improvements over prior zero-shot VLN methods.

## Conditions and scope

Zero-shot setting; gap to fine-tuned methods remains. Evaluated in R2R and REVERIE only.

## Linked ideas

## Open questions

- Can this approach generalize to real-world noisy environments?
