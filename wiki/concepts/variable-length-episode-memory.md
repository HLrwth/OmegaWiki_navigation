---
title: "Variable-Length Episode Memory"
aliases: ["memory bank", "variable-length memory bank", "episode memory buffer"]
tags: [VLN, memory, transformer, temporal-context, navigation]
maturity: active
key_papers:
  - multimodal-transformer-variable-length-memory-vision
first_introduced: "Lin et al. 2022 (MTVM, ECCV)"
date_updated: 2026-05-01
related_concepts:
  - topological-map
  - scene-graph
---

## Definition

A variable-length episode memory stores cross-attention activations or representations from all previous time steps in a growing buffer (memory bank), enabling a navigation agent to access its full history without the fixed-capacity bottleneck of LSTMs or fixed-size state vectors.

## Intuition

Instead of compressing past observations into a fixed hidden vector, the agent keeps all past step representations available as a sequence the transformer can attend to. Longer histories are represented by larger memory banks rather than by lossy compression.

## Variants

- **Cross-attention activation memory** (MTVM): stores per-step attention outputs
- **Key-value memory** (Transformer-XL style): cached KV pairs from previous segments
- **Episodic replay memory** (RL agents): raw observation-action pairs for offline replay

## Known limitations

- Memory grows linearly with episode length; no forgetting mechanism
- Inference cost increases for long episodes due to quadratic attention

## Open problems

- Efficient attention over long memory sequences (sparse, hierarchical)
- Learned forgetting or memory consolidation for very long navigation sessions

## Key papers

- [[multimodal-transformer-variable-length-memory-vision]]
