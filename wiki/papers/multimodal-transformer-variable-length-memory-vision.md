---
title: "Multimodal Transformer with Variable-length Memory for Vision-and-Language Navigation"
slug: "multimodal-transformer-variable-length-memory-vision"
arxiv: "2205.10945"
venue: "ECCV"
year: 2022
tags: [vision-language-navigation, transformer, memory, temporal-context, VLN]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: [MTVM, VLN, multimodal transformer, variable-length memory, temporal context, R2R, CVDN]
domain: Robotics
code_url: "https://github.com/clin1223/MTVM"
cited_by: []
---

## Problem

VLN methods using LSTM decoders or manually designed hidden states represent temporal context as fixed-length vectors, which are insufficient to capture long-term navigation history for complex multi-step instructions.

## Key idea

MTVM: Multimodal Transformer with Variable-length Memory. Models temporal context explicitly by storing activations from previous time steps in a variable-length memory bank, enabling the agent to retain a flexible, unbounded navigation trajectory record. A memory-aware consistency loss further improves joint temporal-linguistic representation.

## Method

Transformer-based VLN architecture. Memory bank: stores cross-attention activations from previous steps, creating variable-length temporal context without LSTM bottleneck. Memory-aware consistency loss: encourages consistent representations across time steps with random masked instructions to improve robustness. Evaluated on R2R and CVDN benchmarks.

## Results

+2% Success Rate on R2R test set. Reduces Goal Progress by 1.5m on CVDN test set. Code publicly available.

## Limitations

Memory bank grows linearly with episode length. No explicit forgetting mechanism — all past activations retained. Inference cost increases for very long trajectories.

## Open questions

- How does MTVM compare to more recent memory architectures (e.g., state space models)?
- Can variable-length memory be applied to object navigation tasks beyond VLN?

## My take

A clean architectural improvement for VLN temporal modeling. The variable-length memory bank is a simple but effective way to avoid the fixed-capacity bottleneck of LSTMs. The memory-aware consistency loss is an underappreciated regularization idea.

## Related

- [[vision-language-navigation]]
- [[scene-graph-memory]]
- [[topological-map]]
- [[variable-length-episode-memory]]

## Claims

- supports: [[variable-length-memory-bank-improves-vln]]
