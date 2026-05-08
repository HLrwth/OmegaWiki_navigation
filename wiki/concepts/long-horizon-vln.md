---
title: "Long-Horizon Vision-Language Navigation"
aliases: ["LH-VLN", "multi-stage VLN", "long-horizon embodied navigation"]
tags: [VLN, benchmark, memory, planning, embodied-ai]
maturity: emerging
key_papers:
  - towards-long-horizon-vln
  - pokegym-long-horizon-benchmark
  - three-step-nav-hierarchical-global-local
  - where-did-go-wrong-failure-attribution
  - livevln-breaking-stop-go-loop
first_introduced: "2024"
date_updated: 2026-05-06
related_concepts:
  - variable-length-episode-memory
  - pure-visual-game-benchmark
---

## Definition

Long-horizon VLN evaluates agents on instructions that require multiple linked subtasks, sustained memory, replanning, and coherent progress over many action steps.

It differs from classic single-route VLN because success depends on preserving task state across stages, not merely following a short path description.

## Key ingredients

- Multi-stage instructions with logical dependency between subtasks.
- Long action horizons where memory cannot simply grow without control.
- Subtask-level metrics, because full-task success may be near zero.
- Stop/verification mechanisms that know when a stage has actually been completed.

## Key papers

- [[towards-long-horizon-vln]]: Introduces LH-VLN, NavGen, LHPR-VLN, ISR/CSR/CGT metrics, and MGDM memory.
- [[pokegym-long-horizon-benchmark]]: Evaluates long-horizon visually driven agents in a 3D game, emphasizing physical deadlock recovery and pure-pixel control.
- [[three-step-nav-hierarchical-global-local]]: Uses look-forward decomposition, look-now local grounding, and look-backward trajectory auditing to reduce drift in zero-shot VLN-CE.
- [[where-did-go-wrong-failure-attribution]]: Diagnoses long-trajectory failures by attributing them to perception, memory, planning, or decision capabilities.
- [[livevln-breaking-stop-go-loop]]: Treats runtime continuity as a long-horizon deployment issue, hiding sense/inference latency behind guarded action buffers.

## Known limitations

Current agents often achieve very low full-task success. Diagnostic metrics are useful, but the field still needs methods that turn subtask progress into reliable end-to-end completion.
