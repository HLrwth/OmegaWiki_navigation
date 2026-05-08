---
title: "History Aware Multimodal Transformer for Vision-and-Language Navigation"
slug: "history-aware-multimodal-transformer-vision-language"
arxiv: "2110.13309"
venue: "NeurIPS"
year: 2021
tags: [VLN, transformer, history-aware, multimodal, ViT, long-horizon, R2R]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: "6f681faaa985ed38bc9b30777d57d9e1e3765861"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 358
keywords: [HAMT, VLN, history-aware, ViT, hierarchical, panoramic, multimodal transformer, R2R, REVERIE, CVDN]
key_concepts: [variable-length-episode-memory, long-horizon-vln]
related_papers:
  - multimodal-transformer-variable-length-memory-vision
  - dual-anchoring-state-drift-vln
  - think-global-act-local-dual-scale
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Most VLN agents before HAMT encoded navigation history with recurrent hidden states. That compresses all previous observations and actions into a fixed-size vector, which is brittle for long trajectories, high-level instructions, and tasks that require remembering where the agent came from.

## Key idea

HAMT replaces recurrent state tracking with explicit transformer encoding of the full panoramic history. It first encodes single views, then relations within each panorama, then temporal relations across the sequence of panoramas, and finally combines text, history, and the current observation for action prediction.

## Method

- **Inputs:** instruction tokens, current panoramic observation, candidate navigable viewpoints, and all previous panoramic observations plus executed actions.
- **Hierarchical history encoder:** ViT-B/16 encodes view images; a panoramic transformer models spatial relations among 36 views; temporal encoding models the sequence of panorama embeddings and action angles.
- **Complexity motivation:** flattened history over every view has high cost; temporal-only history is cheap but can miss side-view landmarks. HAMT keeps panorama information while compressing each step before temporal attention.
- **Cross-modal transformer:** text, history, and current observation are jointly encoded for next-action prediction.
- **Proxy tasks:** masked language modeling, masked region modeling, instruction-trajectory matching, single-step action prediction/regression, and spatial relationship prediction.
- **Fine-tuning:** reinforcement learning plus imitation learning, with task-specific reward design for R2R, RxR, R4R, R2R-Last, REVERIE, CVDN, and the paper's R2R-Back setup.
- **New task variants:** R2R-Back appends a return-to-start command and reverse path; R2R-Last keeps only the final sentence to mimic high-level goal instructions.

## Results

- On R2R, HAMT reports validation-unseen NE 3.62, SR 66, SPL 61, compared with RecBERT 3.93/63/57. On test unseen, HAMT reports NE 3.93, SR 65, SPL 60.
- The history-encoding ablation shows hierarchical history is better than recurrent or temporal-only history under the same ResNet152 setup: val-unseen SR/SPL are recurrent 52.2/47.0, temporal-only 53.2/48.0, hierarchical 54.4/48.7.
- Proxy-task training matters: with ResNet152, val-unseen SR/SPL improves from 54.4/48.7 without proxy tasks to 63.5/57.5 with proxy tasks.
- End-to-end ViT training gives the best R2R val-unseen SPL in the ablation: 60.9.
- On R4R val unseen, HAMT reports NE 6.09, SR 44.6, CLS 57.7, nDTW 50.3, SDTW 31.8, improving over RecBERT especially on path-fidelity metrics.
- On R2R-Back val unseen, HAMT reports SR 57.2, SPL 53.1, nDTW 65.1, SDTW 49.5, far above RecBERT's 41.1/37.7/58.2/35.6.
- On CVDN, HAMT reports test Goal Progress 5.58 versus MT-RCM+EnvAg 3.91.

## Limitations

- HAMT assumes panoramic observations at every step; transferring to narrow-FOV robots is not automatic.
- The model still grows with episode history, even though hierarchical encoding reduces the cost compared with flattening every view token.
- The memory is visual-history centered; it does not explicitly represent instruction progress or persistent landmark state, which later papers such as Dual-Anchoring target directly.

## Open questions

- How does HAMT compare to more recent Video-LLM VLN agents that process image streams directly?
- Can HAMT's hierarchical history be applied to non-panoramic observation setups?
- Can the hierarchical history be combined with explicit state-drift supervision?

## My take

HAMT is the strongest "make the history explicit" baseline before the Video-LLM era. It is also a useful contrast to MTVM: HAMT stores panoramic observation history, while MTVM stores cross-modal action activations. Dual-Anchoring later argues that even these richer histories still need explicit progress and landmark anchors.

## Related

- [[vision-language-navigation]]
- [[variable-length-episode-memory]]
- [[topological-map]]
- [[multimodal-transformer-variable-length-memory-vision]]: MTVM stores cross-modal activations from past actions, while HAMT hierarchically encodes all panoramic observations and actions.
- [[dual-anchoring-state-drift-vln]]: Dual-Anchoring addresses a gap left by history encoders: history may be present but not explicitly aligned to completed instruction progress or remembered landmarks.

## Claims

- supports: [[hierarchical-history-encoding-improves-vln-long-horizon]]
