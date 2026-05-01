---
title: "LM-Nav: Robotic Navigation with Large Pre-Trained Models of Language, Vision, and Action"
slug: lm-nav-robotic-navigation-large
arxiv: "2207.04429"
venue: CoRL
year: 2022
tags: [navigation, LLM, CLIP, zero-shot, robotic-navigation, VLN, foundation-models, embodied-ai]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: [LM-Nav, ViNG, CLIP, GPT-3, instruction-following, no-training, natural language navigation, outdoor]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Goal-conditioned navigation policies can be trained on large unannotated trajectory datasets, but specifying goals via images is unnatural. Language provides a better interface, but existing language-conditioned navigation requires expensive trajectory-language annotation. A high-level language interface without language-annotated robot data is needed.

## Key idea

LM-Nav: combine three pre-trained models without any fine-tuning or language-annotated data: (1) **ViNG** (navigation model trained on image goals), (2) **CLIP** (image-language association), (3) **GPT-3** (language model for instruction decomposition). GPT-3 parses instructions into a list of visual landmarks; CLIP finds the best images in the topological map matching each landmark; ViNG navigates between matched landmarks.

## Method

1. **GPT-3**: Decomposes natural language instruction into a sequence of visual landmark descriptions.
2. **CLIP**: Scores each topological map node image against each landmark description.
3. **ViNG**: Navigates between consecutive matched landmark nodes using the image-goal navigation policy.
4. **Composition**: No fine-tuning of any component; zero-shot composition of pre-trained models.

## Results

- Demonstrated long-horizon navigation through complex outdoor environments from natural language instructions
- Works without any language-annotated robot training data
- Shows emergent instruction-following from composition of pre-trained models

## Limitations

- Landmark matching via CLIP can fail for visually ambiguous or similar locations
- Sequential landmark following is brittle — errors in early steps propagate
- ViNG requires a navigability graph (topological map) pre-built from the environment
- Outdoor-focused; limited indoor evaluation

## Open questions

- Can LM-Nav be extended to online topological map construction?
- How to handle instruction ambiguity or landmark not found?

## My take

Seminal paper showing that pre-trained foundation models can be composed zero-shot for robotic navigation. The ViNG+CLIP+GPT-3 combination is elegant and prescient — it predates the foundation model for robotics wave. Highly influential for subsequent LLM/VLM navigation papers.

## Related

- [[topological-map]] — ViNG operates on a topological map of the environment
- [[vision-language-navigation]] — primary task domain
- [[zero-shot-navigation]] — zero-shot instruction-following navigation
