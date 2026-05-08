---
title: "CLIP-Nav: Using CLIP for Zero-Shot Vision-and-Language Navigation"
slug: "clip-nav-using-clip-zero-shot"
arxiv: "2211.16649"
venue: "CoRL Workshop"
year: 2022
tags: [VLN, CLIP, zero-shot, vision-language, generalization, REVERIE]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "a2746d9c3445885b18e8204c96199e98a3e0232a"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 88
keywords: [CLIP-Nav, VLN, zero-shot, CLIP, language grounding, REVERIE]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Supervised VLN models overfit to seen environments and show large performance drops on unseen environments. A zero-shot approach that does not require any dataset-specific training could generalize better.

## Key idea

CLIP-Nav: use CLIP directly for zero-shot VLN by scoring candidate views against the natural language instruction at each step. No dataset-specific training — CLIP's pretrained vision-language alignment drives navigation decisions from natural language referring expressions.

## Method

At each step, score all navigable views using CLIP similarity to the language instruction. Select the highest-scoring viewpoint. Backtracking variant (Seq CLIP-Nav) uses a sequential CLIP score over the history of visited views. Evaluated on REVERIE benchmark.

## Results

Surpasses the supervised baseline on REVERIE in both SR and SPL. Shows more consistent performance across unseen environments (measured by Relative Change in Success, RCS) compared to fully supervised SOTA.

## Limitations

CLIP navigates using similarity scoring, not explicit reasoning — prone to perceptual aliasing and failure on fine-grained multi-step instructions. Limited to single-step scoring without long-term memory.

## Open questions

- Can CLIP-Nav be improved with memory over the visited trajectory?
- How does it compare with more recent VLM-based navigation agents?

## My take

A clean demonstration of zero-shot VLN with CLIP. The RCS metric insight (supervised models degrade more in unseen environments) is a useful critique of the standard supervised VLN evaluation paradigm.

## Related

- [[vision-language-navigation]]
- [[open-vocabulary-perception]]
- [[zero-shot-navigation]]

## Claims

- supports: [[zero-shot-vlm-generalizes-better-to-unseen-environments]]
