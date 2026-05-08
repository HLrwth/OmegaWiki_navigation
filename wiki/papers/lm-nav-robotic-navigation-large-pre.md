---
title: "LM-Nav: Robotic Navigation with Large Pre-Trained Models of Language, Vision, and Action"
slug: "lm-nav-robotic-navigation-large-pre"
arxiv: "2207.04429"
venue: "CoRL"
year: 2022
tags: [vision-language-navigation, LLM, zero-shot, outdoor-navigation, CLIP, GPT-3]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "cdf54c147434c83a4a380916b6c1279b0ca19fc2"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 680
keywords: [LM-Nav, navigation, GPT-3, CLIP, ViNG, zero-shot, unannotated data]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Goal-conditioned navigation policies trained on large unannotated datasets generalize well to real-world settings, but require images as goal specifications (unnatural interface). Using language as goal specification typically requires expensive language-annotated trajectory datasets.

## Key idea

LM-Nav: robotic navigation system combining three pre-trained models — ViNG (navigation), CLIP (image-language association), GPT-3 (language modeling) — without any fine-tuning or language-annotated robot data. GPT-3 decomposes language instructions into landmark sequences; CLIP matches landmarks to observed images; ViNG navigates between them.

## Method

(1) GPT-3 parses natural language instructions into sequences of text landmark descriptions. (2) CLIP matches text landmarks to images from the robot's observation history. (3) ViNG (visual navigation with goals) executes navigation between matched image waypoints. Zero-shot: no task-specific training, no language-annotated data.

## Results

Demonstrated long-horizon navigation through complex outdoor environments from natural language instructions on a real mobile robot. System generalizes to novel language descriptions without retraining.

## Limitations

Performance depends on GPT-3 landmark parsing quality. CLIP matching accuracy degrades in appearance-similar environments. ViNG requires prior exploration of the environment.

## Open questions

- How does LM-Nav fail in environments not covered by the pre-exploration map?
- Can the system be extended to handle instructions with spatial reasoning ("turn left after the tree")?

## My take

A landmark paper (high citations) that demonstrated zero-shot language-conditioned navigation by composing pre-trained models. The "zero-shot via composition" approach has been widely influential. The outdoor real-world demonstration was ahead of its time.

## Related

- [[vision-language-navigation]]
- [[zero-shot-navigation]]
- [[open-vocabulary-perception]]
- [[rapid-exploration-open-world-navigation-latent]] — earlier paper establishing the topological-graph navigation framework LM-Nav adds language grounding to
