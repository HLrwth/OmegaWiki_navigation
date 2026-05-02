---
title: "Hierarchical ViT encoding of full navigation history improves VLN performance across instruction types and trajectory lengths"
slug: "hierarchical-history-encoding-improves-vln-long-horizon"
tags: [VLN, history, transformer, ViT, long-horizon, multimodal]
confidence: 0.90
status: supported
source_papers:
  - history-aware-multimodal-transformer-vision-language
date_added: 2026-05-01
---

## Statement

Encoding all past panoramic observations with a hierarchical ViT (image → panorama → trajectory levels) enables SOTA VLN performance across fine-grained, high-level, dialog, and long-horizon navigation tasks — with particularly strong advantages for longer trajectories compared to recurrent history encoders.

## Evidence

- `{source: history-aware-multimodal-transformer-vision-language, type: supports}` — HAMT achieves SOTA on R2R, RxR, REVERIE, CVDN, R4R, R2R-Back; ablations confirm hierarchical history is key for long-horizon tasks.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does the long-horizon advantage persist when VLM-native approaches replace ViT history encoders?
