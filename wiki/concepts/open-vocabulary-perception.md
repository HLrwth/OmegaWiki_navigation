---
title: "Open-Vocabulary Perception"
aliases: ["open-vocabulary object detection", "open-world perception", "open-vocabulary recognition"]
tags: [VLM, CLIP, zero-shot, perception, embodied-ai, open-vocabulary]
maturity: active
key_papers:
  - conceptgraphs-open-vocabulary-3d-scene-graphs
  - hierarchical-open-vocabulary-3d-scene-graphs
  - cows-pasture-baselines-benchmarks-language-driven
  - esc-exploration-soft-commonsense-constraints-zero
  - vint-foundation-model-visual-navigation
  - one-map-find-them-all
  - llm-grounder
  - msgnav-3d-scene-graphs
  - div-nav-spatial-relationships
  - singer-onboard-vln-drones
  - fsunav-fast-safe-universal-navigation
  - film-nav-efficient-vlm-adaptation
  - openmap-visual-language-mapping
  - drive-nav-directional-reasoning
  - robohop-topological-navigation
first_introduced: "CLIP (Radford et al., 2021); adapted for robot perception 2022–2023"
date_updated: 2026-05-06
related_concepts:
  - scene-graph
  - topological-map
  - instruction-to-instance-grounding
---

## Definition

Open-vocabulary perception refers to the ability to detect, segment, and recognize objects described by **arbitrary natural language** — not just a fixed set of training categories. This contrasts with closed-vocabulary detectors (COCO: 80 classes, ImageNet: 1000 classes) which fail on objects outside their training distribution.

The core mechanism is **vision-language alignment**: a shared embedding space (typically trained with contrastive objectives on image-text pairs) where text descriptions and image regions can be directly compared.

## Key Models

| Model | Role | How used in navigation |
|-------|------|----------------------|
| **CLIP** (Radford et al., 2021) | Vision-language encoder | Zero-shot object recognition, frontier scoring |
| **SAM** (Kirillov et al., 2023) | Class-agnostic instance segmentation | Extract object masks without specifying classes |
| **LLaVA / GPT-4V** | Visual question answering | Describe scene content in natural language |
| **OWL-ViT / Grounding DINO** | Open-vocabulary detection | Detect objects specified by text query at runtime |
| **SEEM / OpenSeg** | Open-vocabulary panoptic segmentation | Pixel-level understanding of any object category |

## Why It Matters for Navigation

Classical navigation systems require pre-specified object categories. A robot looking for "the red mug my colleague left on the conference table" cannot rely on a detector trained on COCO categories. Open-vocabulary perception enables:

- **Instruction following at arbitrary granularity** — "find the whiteboard near the door" is resolved without training on "whiteboard" examples
- **Dynamic goal specification** — goals can be specified at runtime in natural language
- **Scene graph construction without a fixed ontology** — ConceptGraphs and HOV-SG both rely on CLIP+SAM to build object nodes without pre-specifying what objects exist in the scene
- **Reusable semantic maps** — [[one-map-find-them-all]] stores CLIP-aligned patch features and uncertainty in a persistent map so later object queries reuse earlier exploration
- **Compositional grounding with tools** — [[llm-grounder]] uses an LLM agent to decompose target/landmark relations and call open-vocabulary 3D grounders on simpler subqueries
- **Spatial relation search** — [[div-nav-spatial-relationships]] decomposes relational instructions into object-level map queries, intersects their similarity maps, and validates the relation with an LVLM
- **Open-vocabulary drone guidance** — [[singer-onboard-vln-drones]] turns CLIPSeg query heatmaps into onboard low-level drone control
- **Instance-level map grounding** — [[openmap-visual-language-mapping]] merges multi-view masks using structural-semantic consensus, then grounds free-form navigation instructions to specific map instances
- **Universal semantic goal parsing** — [[fsunav-fast-safe-universal-navigation]] uses a VLM to parse object categories, instance images, text targets, and open-vocabulary goals into a unified semantic navigation stack
- **Fine-tuned frontier decisions** — [[film-nav-efficient-vlm-adaptation]] keeps open-vocabulary detection/segmentation for target recognition, but fine-tunes a VLM to choose frontier candidates more efficiently than frozen frontier scoring
- **Direction-guided target grounding** — [[drive-nav-directional-reasoning]] uses Qwen3-VL to enrich target prompts from representative direction views, then uses SAM3 plus cross-frame verification to suppress false positives
- **Segment-level topological grounding** — [[robohop-topological-navigation]] uses SAM segments, CLIP text matching, and DINO/DINOv2 instance descriptors so open-vocabulary objects become graph nodes for topological planning

## Limitations Relevant to Navigation

- **No precise 3D localization**: CLIP-based matching gives semantic similarity, not metric position — requires explicit 3D fusion (depth, pose)
- **Ambiguity at fine granularity**: CLIP struggles to distinguish "the red mug" from "the blue mug" without careful prompt engineering
- **Processing speed**: SAM at full resolution is slow (~500ms per frame); navigation requires real-time operation
- **Hallucination in VQA models**: LLaVA/GPT-4V sometimes describe objects that aren't present — this contaminates scene graphs if used for node creation

## Role in Closed-Loop FM ↔ SG Research

Open-vocabulary perception is the **sensing layer** that feeds the scene graph. In a closed-loop FM↔SG system:
- CLIP embeddings on scene graph nodes enable the foundation model to query the graph by describing a target in natural language
- Per-node visual embeddings allow the system to detect when the observed scene is inconsistent with the predicted state (e.g., "the model expected a dining table here, but CLIP similarity to 'office desk' is higher")
- This cross-modal consistency check is a promising mechanism for failure detection without ground-truth supervision
