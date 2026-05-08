---
title: "Variable-Length Episode Memory"
aliases: ["memory bank", "variable-length memory bank", "episode memory buffer"]
tags: [VLN, memory, transformer, temporal-context, navigation]
maturity: active
key_papers:
  - multimodal-transformer-variable-length-memory-vision
  - history-aware-multimodal-transformer-vision-language
  - towards-long-horizon-vln
first_introduced: "Lin et al. 2022 (MTVM, ECCV)"
date_updated: 2026-05-06
related_concepts:
  - topological-map
  - scene-graph
---

## Definition

A variable-length episode memory stores cross-attention activations, panoramic history summaries, or other per-step representations from previous time steps in a growing buffer, enabling a navigation agent to access its history without the fixed-capacity bottleneck of LSTMs or fixed-size state vectors.

## Intuition

Instead of compressing past observations into a fixed hidden vector, the agent keeps all past step representations available as a sequence the transformer can attend to. Longer histories are represented by larger memory banks rather than by lossy compression.

## Variants

- **Cross-attention activation memory** (MTVM): stores per-step attention outputs
- **Hierarchical panoramic history** (HAMT): compresses each panorama, then encodes temporal relations across the full observation-action history
- **Key-value memory** (Transformer-XL style): cached KV pairs from previous segments
- **Episodic replay memory** (RL agents): raw observation-action pairs for offline replay
- **Adaptive memory blurring** ([[towards-long-horizon-vln]]): merges adjacent short-term memories when the sequence grows too long, while long-term memory retrieves relevant observation-action examples from the dataset

## Known limitations

- Memory grows linearly with episode length; no forgetting mechanism
- Inference cost increases for long episodes due to quadratic attention

## Open problems

- Efficient attention over long memory sequences (sparse, hierarchical)
- Learned forgetting or memory consolidation for very long navigation sessions

## Key papers

- [[multimodal-transformer-variable-length-memory-vision]]
- [[history-aware-multimodal-transformer-vision-language]]
- [[towards-long-horizon-vln]]
