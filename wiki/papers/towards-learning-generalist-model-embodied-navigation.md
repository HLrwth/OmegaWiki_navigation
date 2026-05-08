---
title: "Towards Learning a Generalist Model for Embodied Navigation"
slug: "towards-learning-generalist-model-embodied-navigation"
arxiv: ""
venue: "CVPR"
year: 2024
tags: [llm, generalist, navigation, multi-task, schema-based-instruction, embodied-navigation, VLN]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "d8aca097ddc0062828948655d3a97e4204881582"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 151
keywords: [NaviLLM, generalist navigation, schema-based instruction, CVDN, SOON, ScanQA, embodied QA]
domain: Robotics
code_url: "https://github.com/LaVi-Lab/NaviLLM"
cited_by: []
---

## Problem

Existing embodied navigation models are task-specific and lack generalizability to unseen scenarios. A single generalist model that handles diverse navigation tasks (VLN, EQA, 3D captioning) is lacking.

## Key idea

NaviLLM: adapts LLMs to embodied navigation via schema-based instruction that casts diverse tasks as generation problems. This unified formulation allows training on diverse datasets from multiple tasks. First generalist model for embodied navigation.

## Method

LLM backbone adapted for navigation. Schema-based instruction: each task type mapped to a generation problem format. Training: diverse datasets from multiple embodied navigation tasks. Evaluation: CVDN, SOON, ScanQA + zero-shot unseen tasks (EQA, 3D captioning).

## Results

SOTA on CVDN, SOON, and ScanQA. 29% improvement on CVDN goal progress over prior SOTA. Strong generalizability to unseen tasks including embodied QA and 3D captioning.

## Limitations

LLM backbone has high computational cost. Schema-based instruction may not capture fine-grained navigation control. Evaluated primarily in simulation (R2R-derived environments).

## Open questions

- Does NaviLLM's schema-based approach scale to open-world physical deployment?
- Can it handle simultaneous multi-task inference rather than serial task execution?

## My take

A clean demonstration that LLMs can serve as generalist navigation backbones with schema-based instruction. The 29% CVDN improvement is substantial. The generalization to unseen tasks (EQA, 3D captioning) from navigation training is the most interesting finding.

## Related

- [[vision-language-navigation]]
- [[omninav-unified-framework-prospective-exploration-visual]]

## Claims

- supports: [[general-instruction-understanding-bottleneck-unified-nav]]
