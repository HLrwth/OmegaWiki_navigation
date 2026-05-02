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
s2_id: ""
keywords: [HAMT, VLN, history-aware, ViT, hierarchical, panoramic, multimodal transformer, R2R, REVERIE, CVDN]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Most VLN agents encode navigation history using recurrent hidden states (LSTMs), which are limited in capturing long-horizon trajectory context. Explicit history encoding with transformers is underexplored.

## Key idea

HAMT (History Aware Multimodal Transformer): encodes all past panoramic observations using a hierarchical Vision Transformer: (1) ViT per individual image; (2) spatial relation modeling between images in a panorama; (3) temporal relation modeling between panoramas in history. Jointly combines text, history, and current observation for next-action prediction.

## Method

Hierarchical ViT: image-level → panorama-level → trajectory-level encoding. Proxy tasks: single-step action prediction and spatial relation prediction for pretraining. RL fine-tuning for navigation policy. Evaluated on R2R, RxR, R2R-Last, REVERIE, CVDN, R4R, R2R-Back.

## Results

SOTA on R2R (fine-grained), RxR, R2R-Last, REVERIE (high-level), CVDN (dialog), R4R, R2R-Back (long-horizon). Particularly effective for longer trajectories.

## Limitations

Quadratic attention complexity over long histories. Requires full panoramic observation at every step — compute-intensive.

## Open questions

- How does HAMT compare to more recent VLM-based VLN agents that process images directly?
- Can HAMT's hierarchical history be applied to non-panoramic observation setups?

## My take

A landmark architecture for VLN — the hierarchical ViT for history encoding is principled and generalizes across many VLN task variants. Established history-aware transformer modeling as the standard approach for VLN.

## Related

- [[vision-language-navigation]]
- [[variable-length-episode-memory]]
- [[topological-map]]

## Claims

- supports: [[hierarchical-history-encoding-improves-vln-long-horizon]]
