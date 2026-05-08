---
title: "Think Global, Act Local: Dual-scale Graph Transformer for Vision-and-Language Navigation"
slug: think-global-act-local-dual-scale
arxiv: "2202.11742"
venue: CVPR
year: 2022
tags: [VLN, vision-language-navigation, topological-map, graph-transformer, embodied-ai, navigation, CV]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "0f01088765729402e903ec560f3246f884d324f8"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 243
keywords: [DUET, dual-scale, graph transformer, topological map, vision-and-language navigation, REVERIE, SOON, R2R]
domain: CV
code_url: "https://cshizhe.github.io/projects/vln_duet.html"
cited_by: []
---

## Problem

Vision-and-language navigation (VLN) agents must follow natural language instructions to reach a target location in an unseen environment. Two complementary abilities are required: (1) fine-grained language grounding to associate instruction words with visual observations, and (2) efficient long-range exploration to plan paths across many steps. Prior approaches were limited to local action spaces (moving only to neighboring nodes), causing inefficient backtracking, or used topological maps but relied on recurrent architectures and coarse visual representations that hurt language grounding.

## Key idea

DUET (Dual-scale Graph Transformer) builds an online topological map and reasons at two scales simultaneously: a **coarse-scale** graph encoder that operates over all map nodes (global action space) and a **fine-scale** encoder that attends to the current panorama and objects (local fine-grained grounding). A learned dynamic fusion gate combines the two scales' action predictions at each step, enabling both efficient global exploration and precise object-level grounding.

## Method

1. **Topological Mapping**: At each step, the agent adds newly observed nodes (visited, navigable, current) to a growing graph G_t. Visited nodes get full panoramic features; partially observed navigable nodes get averaged partial-view embeddings.
2. **Coarse-scale Cross-modal Encoder**: A graph-aware self-attention (GASA) transformer encodes the full map graph with topology-aware attention (bias from pairwise distance matrix), cross-attends to instruction tokens, and scores all map nodes as global action candidates.
3. **Fine-scale Cross-modal Encoder**: A standard cross-modal transformer encodes the current panorama images and object features against the instruction, producing local action scores.
4. **Dynamic Fusion**: A sigmoid gate (conditioned on stop-token embeddings from both scales) blends coarse global scores with fine local scores mapped to global space via a backtrack aggregation.
5. **Training**: Pretraining with behavior cloning (SAP, OG) + MLM + MRC auxiliary tasks. Fine-tuning with a Pseudo Interactive Demonstrator (PID) — an oracle that provides supervision along sampled trajectories, mitigating distribution shift without full RL.

## Results

- **REVERIE val unseen**: SR 46.98%, SPL 33.73%, RGS 32.15% — surpasses prior SOTA HAMT by +14% SR, +3.5% SPL, +5.75% RGSPL
- **REVERIE test unseen**: SR 52.51%, SPL 36.06% — surpasses HAMT by +22% SR
- **SOON val unseen**: SR 36.28%, SPL 22.58% — surpasses GBE by +20.5% SR
- **R2R val unseen**: SR 72%, SPL 60% — surpasses HAMT by +7% SR

## Limitations

- Restricted to discrete graph environments (Matterport3D); does not handle continuous navigation
- Gap between seen and unseen environments indicates imperfect generalization
- Augmented synthetic instructions did not help during policy fine-tuning
- Topological map must be rebuilt for each new environment; no cross-episode memory transfer

## Open questions

- Can online topological map construction be applied to continuous real-world robot navigation?
- How does dual-scale reasoning scale to very large buildings with hundreds of nodes?
- Can the approach be extended to handle dynamic obstacles or articulated objects?

## My take

DUET is a clean and influential paper that effectively solves the tension between global exploration (needs coarse map reasoning) and fine-grained grounding (needs detailed local features) in VLN. The dynamic fusion gate is elegant. The PID training strategy is a practical alternative to RL for distribution-shift correction. The 20%+ SR improvements on REVERIE are substantial. Primary limitation is confinement to discrete simulated environments.

## Related

- [[topological-map]] — core data structure; DUET builds online topological maps during navigation
- [[vision-language-navigation]] — primary task domain
- [[dual-scale-graph-encoding-improves-vln]] — claim supported by this paper's ablations and benchmark results
