---
title: "Dual-scale graph encoding combining coarse global maps and fine local observations outperforms single-scale VLN agents"
slug: dual-scale-graph-encoding-improves-vln
status: supported
confidence: 0.85
tags: [VLN, topological-map, graph-transformer, dual-scale, embodied-ai]
domain: CV
source_papers:
  - think-global-act-local-dual-scale
evidence:
  - source: think-global-act-local-dual-scale
    type: supports
    strength: strong
    detail: "DUET achieves +14% SR on REVERIE val unseen and +22% SR on REVERIE test unseen over prior SOTA HAMT; dual-scale fusion outperforms either scale alone in all ablations"
conditions: "Evaluated on discrete graph environments (Matterport3D); results may not transfer directly to continuous or real-world settings"
date_proposed: 2026-04-30
date_updated: 2026-04-30
---

## Statement

Combining a coarse-scale graph transformer over the full topological map (global action space) with a fine-scale cross-modal encoder over current panoramic observations, fused dynamically, leads to significantly better VLN performance than either scale alone or prior recurrent/sequential approaches.

## Evidence summary

DUET (Chen et al., 2022) demonstrates this on three benchmarks (REVERIE, SOON, R2R) with large margins. Ablations confirm both scales are necessary: the coarse scale enables exploration (high OSR/SPL), the fine scale enables precise stop and object grounding (high SR/OSR ratio).

## Conditions and scope

Results are on Matterport3D discrete navigation graphs. Generalization to continuous environments or non-panoramic cameras is not validated.

## Counter-evidence

None in this paper; future continuous-environment VLN papers may challenge generalization.

## Linked ideas

## Open questions

- Does dual-scale benefit persist in zero-shot VLM/LLM-based agents?
- Can a single unified scale with adaptive resolution achieve the same benefit?
