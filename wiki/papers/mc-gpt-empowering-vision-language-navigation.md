---
title: "MC-GPT: Empowering Vision-and-Language Navigation with Memory Map and Reasoning Chains"
slug: "mc-gpt-empowering-vision-language-navigation"
arxiv: "2405.00152"
venue: "IEEE T-ITS"
year: 2024
tags: [vision-language-navigation, LLM, topological-map, reasoning-chains, memory]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "de0f7a600d12d80f9e123bddc0085622eeddfa53"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 3
keywords: [MC-GPT, VLN, topological map, navigation chain of thought, memory, LLM]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

LLM-based VLN methods face limitations in memory construction (no persistent navigation history) and lack diversity of navigation strategies (single reasoning approach). Learning-based methods suffer from high training costs and lack interpretability.

## Key idea

MC-GPT combines: (1) a topological map storing navigation history (viewpoints, objects, spatial relationships) as global action space, and (2) a Navigation Chain of Thoughts (NCoT) module leveraging human navigation examples for diverse strategy generation.

## Method

Topological map: maintains graph of visited viewpoints with object and spatial relationship annotations. NCoT: few-shot prompting with human navigation examples to encourage diverse strategy selection. Integrated pipeline: navigational memory and strategies feed perception and action prediction modules for interpretable navigation decisions.

## Results

Improved navigation ability of LLM on REVERIE and R2R datasets. Enhanced interpretability of navigation reasoning compared to baseline LLM methods.

## Limitations

Topological map grows unboundedly in long episodes. NCoT diversity depends on quality of human navigation examples used as few-shot prompts.

## Open questions

- How does the topological map handle loop closures and perceptual aliasing?
- Can NCoT generalize to navigation styles not present in the human examples?

## My take

A practical approach to improving LLM-based VLN with structured memory and diverse reasoning chains. The combination of explicit topological memory with CoT-based reasoning is complementary and well-motivated.

## Related

- [[topological-map]]
- [[vision-language-navigation]]
- [[scene-graph-memory]]

## Claims

- supports: [[topological-memory-improves-llm-vln]]
