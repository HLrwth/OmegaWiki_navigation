---
title: "Hierarchical ViT encoding of full navigation history improves VLN performance across instruction types and trajectory lengths"
slug: "hierarchical-history-encoding-improves-vln-long-horizon"
tags: [VLN, history, transformer, ViT, long-horizon, multimodal]
confidence: 0.90
status: supported
source_papers:
  - history-aware-multimodal-transformer-vision-language
evidence:
  - source: history-aware-multimodal-transformer-vision-language
    type: supports
    strength: strong
    detail: "HAMT improves controlled R2R val-unseen history encoding from recurrent SR/SPL 52.2/47.0 to hierarchical 54.4/48.7, and reports large gains on R2R-Back and R4R long-horizon settings."
conditions: "Panoramic VLN in Matterport-style navigation graphs; assumes access to full panoramic observations at each step."
date_added: 2026-05-01
date_updated: 2026-05-06
---

## Statement

Encoding all past panoramic observations with a hierarchical ViT (image → panorama → trajectory levels) enables SOTA VLN performance across fine-grained, high-level, dialog, and long-horizon navigation tasks — with particularly strong advantages for longer trajectories compared to recurrent history encoders.

## Evidence

- `{source: history-aware-multimodal-transformer-vision-language, type: supports}` — HAMT reports R2R val-unseen SR/SPL 66/61, R4R val-unseen CLS 57.7 and nDTW 50.3, and R2R-Back val-unseen SR/SPL 57.2/53.1. Its history ablation improves over recurrent history on R2R val-unseen from SR/SPL 52.2/47.0 to 54.4/48.7 under the controlled ResNet152 setup.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does the long-horizon advantage persist when VLM-native approaches replace ViT history encoders?
