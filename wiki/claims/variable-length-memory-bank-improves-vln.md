---
title: "Variable-length memory banks outperform fixed-capacity LSTM hidden states for VLN temporal context"
slug: "variable-length-memory-bank-improves-vln"
tags: [VLN, memory, transformer, LSTM, temporal-context]
confidence: 0.75
status: supported
source_papers:
  - multimodal-transformer-variable-length-memory-vision
evidence:
  - source: multimodal-transformer-variable-length-memory-vision
    type: supports
    strength: moderate
    detail: "MTVM improves R2R test SR/SPL to 65/59 versus VLN-BERT 63/57, and its cross-modal memory ablation reaches R2R val-unseen SR/SPL 65.7/59.4 versus recurrent-state 63/57."
conditions: "R2R and CVDN VLN settings with relatively short-to-medium episodes; memory cost grows with trajectory length."
date_added: 2026-05-01
date_updated: 2026-05-06
---

## Statement

Replacing LSTM-based fixed-length hidden states with a variable-length memory bank (storing past cross-attention activations) improves success rate and goal progress in vision-and-language navigation benchmarks.

## Evidence

- `{source: multimodal-transformer-variable-length-memory-vision, type: supports}` — MTVM reports R2R test NE/SR/SPL 3.85/65/59 versus VLN-BERT 4.09/63/57; on CVDN test it reports Goal Progress 4.23/4.46/4.82 under Oracle/Navigator/Mixed settings, above ORIST 2.78/3.17/3.15.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does this hold when episodes are very long (>20 steps) and memory cost is high?
- How does it compare to SSM-based alternatives (Mamba)?
