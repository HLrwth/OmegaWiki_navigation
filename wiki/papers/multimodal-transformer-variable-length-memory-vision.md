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
s2_id: "ec89d1e7605df32abe200e57392968e8beca2fa5"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 0
keywords: [MTVM, VLN, multimodal transformer, variable-length memory, temporal context, R2R, CVDN]
key_concepts: [variable-length-episode-memory]
related_papers:
  - history-aware-multimodal-transformer-vision-language
  - dual-anchoring-state-drift-vln
domain: Robotics
code_url: "https://github.com/clin1223/MTVM"
cited_by: []
---

## Problem

Transformer VLN agents need temporal context, but many earlier approaches either use an LSTM decoder, manually designed recurrent state, or re-encode visual history. MTVM argues that a fixed-length hidden vector is the wrong bottleneck for grounding "what has been completed, what is next, and where to go."

## Key idea

MTVM stores the **cross-modal transformer activation corresponding to the chosen action** at each time step. At the next step, all previous memory tokens are concatenated with current visual and language features. This means the memory records previous vision-language-action interactions, not just raw observations.

## Method

- **Memory update:** after action selection at step `t`, the output activation for that action is appended as memory token `m_t`.
- **Memory input:** at step `t+1`, the transformer attends to the variable-length memory bank plus current visual and language tokens.
- **Consistency loss:** during training, the model compares output distributions from the full instruction and from a randomly word-dropped instruction, encouraging memory-aware grounding rather than overfitting to language tokens.
- **Benchmarks:** R2R for step-by-step VLN and CVDN/NDH for navigation from dialog history.
- **Initialization:** the model is initialized from pretrained vision-language BERT style components, then trained for VLN with imitation/RL losses and memory consistency.

## Results

- On R2R single-run validation unseen, MTVM reports NE 3.73, SR 66, SPL 59, compared with VLN-BERT 3.93/63/57 and PREVALENT 4.71/58/53.
- On R2R test, MTVM reports NE 3.85, SR 65, SPL 59, compared with VLN-BERT 4.09/63/57.
- On CVDN/NDH test, MTVM reports Goal Progress 4.23/4.46/4.82 under Oracle/Navigator/Mixed settings, compared with ORIST 2.78/3.17/3.15 and PREVALENT 1.67/2.39/2.44.
- The history-encoding ablation shows MTVM's cross-modal memory at val-unseen SR/SPL 65.7/59.4, above VLN-BERT recurrent state 63/57, HAMT hierarchical observations 63.5/57.5, and E.T. oriented observations 59.0/54.5.
- The consistency loss adds +1.7 SR and +0.8 SPL on R2R validation unseen over memory bank alone.
- Memory-size experiments show larger memory helps and variable-length memory performs best, with most R2R paths around four to six steps.

## Limitations

- The memory bank grows linearly with episode length and has no learned forgetting or consolidation mechanism.
- The experiments are mostly short-to-medium R2R trajectories; very long open-world navigation would stress memory cost.
- MTVM stores cross-modal action activations, but does not explicitly label instruction progress or landmark persistence.

## Open questions

- How does MTVM compare to more recent memory architectures such as state-space models?
- Can variable-length memory be applied to object navigation tasks beyond VLN?
- Could a memory bank store explicit progress/landmark tokens rather than opaque activations?

## My take

MTVM is the cleanest answer to the "temporal context is not just an LSTM state" problem. Compared with HAMT, it is less panoramic-map-like and more interaction-memory-like: what gets stored is the action-conditioned cross-modal state. Compared with Dual-Anchoring, it still leaves progress and landmark memory implicit.

## Related

- [[vision-language-navigation]]
- [[scene-graph-memory]]
- [[topological-map]]
- [[variable-length-episode-memory]]
- [[history-aware-multimodal-transformer-vision-language]]: HAMT encodes all panoramic observations hierarchically; MTVM stores previous cross-modal action activations in a growing memory bank.
- [[dual-anchoring-state-drift-vln]]: Dual-Anchoring can be read as a later diagnosis of what opaque memory banks still miss: explicit completed/pending instruction state and remembered landmarks.

## Claims

- supports: [[variable-length-memory-bank-improves-vln]]
