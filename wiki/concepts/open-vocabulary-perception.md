---
title: "Open-Vocabulary Perception"
aliases: ["open-vocabulary object detection", "open-world perception"]
tags: [VLM, CLIP, zero-shot, perception, embodied-ai]
maturity: active
key_papers:
  - conceptgraphs-open-vocabulary-3d-scene-graphs
first_introduced: "CLIP (Radford et al., 2021)"
date_updated: 2026-04-25
related_concepts:
  - scene-graph
  - vision-language-model
---

Provisional note: seeded from raw/notes or raw/web during /init; pending validation from ingested papers.

## Definition

Open-vocabulary perception refers to the ability to detect, segment, or classify objects using arbitrary text queries rather than a fixed label set. Enabled by vision-language models (CLIP, DINO, LLaVA) trained on large image-text datasets, it allows scene understanding without retraining for new categories.

## Intuition

Instead of a model trained on "chair, table, sofa", open-vocabulary models can respond to "pink stuffed whale" or "the object left of the door" by aligning visual regions with text embeddings.

## Variants

- **Open-vocabulary detection**: ground text query to bounding boxes (GLIP, GroundingDINO)
- **Open-vocabulary segmentation**: text-prompted masks (SAM+CLIP, LSeg)
- **Open-vocabulary 3D grounding**: text to 3D region in point cloud or scene graph

## Known limitations

- Hallucination: models may return confident but wrong detections
- Rare or fine-grained categories are less reliable
- Compositionality ("mug to the left of the laptop") is partially handled

## Open problems

- Reliable compositional spatial grounding
- Efficient inference for real-time navigation use cases

## Key papers

- [[open-world-object-manipulation-using-pre]]
