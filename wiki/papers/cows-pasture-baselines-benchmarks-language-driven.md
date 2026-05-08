---
title: "CoWs on Pasture: Baselines and Benchmarks for Language-Driven Zero-Shot Object Navigation"
slug: cows-pasture-baselines-benchmarks-language-driven
arxiv: "2203.10421"
venue: CVPR
year: 2023
tags: [zero-shot-navigation, object-navigation, CLIP, open-vocabulary, benchmark, embodied-ai, L-ZSON]
importance: 4
date_added: 2026-04-30
source_type: tex
s2_id: "742b195fb4c2868a4e60012c8e0bf7db43bb5650"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 285
keywords: [CoW, CLIP on Wheels, language-driven ZSON, L-ZSON, Pasture benchmark, open-vocabulary navigation]
domain: Robotics
code_url: "https://cow.cs.columbia.edu/"
cited_by: []
---

## Problem

Zero-shot object navigation (ZSON) methods are typically trained on a fixed set of object categories and environments, limiting real-world applicability. Language-driven ZSON (L-ZSON) — finding objects described by arbitrary natural language without prior navigation training — is more practical but lacks rigorous evaluation benchmarks and baselines. Existing ZSON benchmarks use simple category labels and do not test spatial/appearance descriptions or hidden objects.

## Key idea

**CLIP on Wheels (CoW)**: adapt open-vocabulary models (CLIP) to L-ZSON without fine-tuning by decomposing navigation into (1) exploration when the target is not located, and (2) target-driven planning when the open-vocabulary model identifies the object. **Pasture benchmark**: a new evaluation with uncommon objects, appearance/spatial descriptions, and hidden objects, covering capabilities existing navigation agents lack.

## Method

1. **CoW Framework**: CLIP-based open-vocabulary object localization + classical exploration policy. No navigation-specific training required.
2. **21 CoW Variants**: Ablate over open-vocabulary models, exploration policies, backbones, prompting strategies, and post-processing.
3. **Pasture Benchmark**: Uncommon object goals, appearance/spatial descriptions, hidden object descriptions across HabitatSim and RoboTHOR.

## Results

- Best CoW matches SOTA ZSON method (trained for 500M steps on MP3D) in navigation efficiency (SPL)
- +15.6 percentage points SR improvement over prior leading RoboTHOR ZSON method
- CoWs struggle with leveraging rich language descriptions but excel at finding uncommon objects
- Provides empirical baseline for the L-ZSON research agenda

## Limitations

- CoW does not leverage rich language descriptions well (spatial/appearance/hidden object goals remain challenging)
- Classical exploration is sample-inefficient; no semantic prior on room types
- CLIP's zero-shot grounding is limited for rare or abstract object descriptions

## Open questions

- How to better ground spatial language descriptions in navigation?
- Can LLM commonsense augment CoW's exploration strategy? (cf. ESC)

## My take

A seminal L-ZSON paper that established both a practical baseline (CoW) and a rigorous benchmark (Pasture). The key finding that simple CLIP + classical exploration matches complex trained ZSON methods is striking. ESC (Zhou et al., 2023) directly builds on this to address CoW's limitation with commonsense reasoning.

## Related

- [[open-vocabulary-perception]] — CoW uses CLIP for open-vocabulary object localization
- [[zero-shot-navigation]] — primary task domain
- [[object-goal-navigation]] — closely related navigation paradigm
