---
title: "Vision-Language Navigation: A Survey and Taxonomy"
slug: vision-language-navigation-survey-taxonomy
arxiv: "2108.11544"
venue: "IEEE TNNLS"
year: 2022
tags: [VLN, vision-language-navigation, survey, taxonomy, embodied-ai, NLP, CV]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "c5936c7a2c3d6e5df105ccfccb8c94227d08de0d"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 62
keywords: [VLN, survey, taxonomy, single-turn, multi-turn, goal-oriented, route-oriented, interactive navigation]
domain: CV
code_url: ""
cited_by: []
---

## Problem

Vision-language navigation (VLN) spans a broad family of tasks — from step-by-step route-following to open-ended goal-oriented exploration to interactive dialogue-guided navigation. A clear taxonomy is lacking, making it difficult to compare approaches across tasks or identify transferable insights.

## Key idea

A comprehensive survey and taxonomy of VLN tasks organized by the nature of language instructions: **single-turn** (instruction given once) vs **multi-turn** (instruction given progressively). Single-turn tasks subdivide into **goal-oriented** (agent must plan path to target) and **route-oriented** (instruction specifies detailed path). Multi-turn tasks subdivide into **passive** (agent only receives instructions) and **interactive** (agent can ask questions).

## Method

Survey methodology: review of VLN literature organized by the proposed taxonomy. Covers benchmarks (R2R, REVERIE, SOON, EQA, ALFRED, etc.), model architectures (Seq2Seq, LSTM, transformer-based, graph-based), training strategies (behavior cloning, RL, data augmentation), and open challenges.

## Results

- Comprehensive taxonomy covering 18+ VLN task variants
- Identifies key limitations: distribution shift between seen/unseen environments, limited generalization, expensive data collection
- Points to future directions: incorporating external knowledge, real-world deployment

## Limitations

- Survey captures literature up to ~2021; rapid field evolution means some recent work is not covered
- Taxonomy focuses on instruction type; does not deeply address environment type or action space differences

## Open questions

- How to transfer VLN policies from simulation to real robots?
- Can multi-turn interactive VLN be more sample-efficient?
- What is the role of external knowledge graphs in grounding?

## My take

Useful orientation paper for newcomers to VLN. The instruction-based taxonomy (single/multi-turn, goal/route-oriented) is intuitive. As a 2022 survey it predates the VLM/LLM-as-navigator wave, so should be read alongside more recent surveys.

## Related

- [[vision-language-navigation]] — primary topic this paper surveys
