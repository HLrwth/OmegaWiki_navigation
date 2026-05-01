---
title: "Variable-length memory banks outperform fixed-capacity LSTM hidden states for VLN temporal context"
slug: "variable-length-memory-bank-improves-vln"
tags: [VLN, memory, transformer, LSTM, temporal-context]
confidence: 0.75
status: supported
source_papers:
  - multimodal-transformer-variable-length-memory-vision
date_added: 2026-05-01
---

## Statement

Replacing LSTM-based fixed-length hidden states with a variable-length memory bank (storing past cross-attention activations) improves success rate and goal progress in vision-and-language navigation benchmarks.

## Evidence

- `{source: multimodal-transformer-variable-length-memory-vision, type: supports}` — MTVM achieves +2% SR on R2R test and -1.5m goal progress on CVDN versus LSTM-based baselines.

## Counter-evidence

None recorded yet.

## Linked ideas

## Open questions

- Does this hold when episodes are very long (>20 steps) and memory cost is high?
- How does it compare to SSM-based alternatives (Mamba)?
