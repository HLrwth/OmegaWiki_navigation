---
slug: towards-long-horizon-vln
title: Towards Long-Horizon VLN
arxiv_id: 2412.09082
s2_id:
year: 2024
venue: Computer Vision and Pattern Recognition
importance: 1
status: landmark
maturity: 3
tags: [vln, long-horizon, benchmark, memory, habitat, multi-stage-navigation]
key_concepts: [long-horizon-vln, variable-length-episode-memory]
related_papers: [history-aware-multimodal-transformer-vision-language, memonav-working-memory-model-visual-navigation, pokegym-long-horizon-benchmark]
cited_by: []
---

# Towards Long-Horizon VLN

## Problem

This paper argues that standard VLN benchmarks mostly evaluate single-stage or short-horizon navigation. Real assistants and service robots need to execute multi-stage instructions, maintain context across long episodes, recover from feedback, and keep decisions coherent across subtasks.

The authors introduce **Long-Horizon Vision-Language Navigation (LH-VLN)** to make those requirements explicit.

## Key idea

The paper contributes a full LH-VLN package:

- **NavGen**, an automated data generation platform for multi-stage VLN tasks.
- **LHPR-VLN**, a benchmark with 3,260 tasks averaging about 150 action steps.
- New subtask-level metrics: **ISR**, **CSR**, and **CGT**.
- **MGDM**, a Multi-Granularity Dynamic Memory model with CoT feedback, short-term memory blurring, and long-term retrieval.

## Method

### NavGen

NavGen uses scene assets from HM3D and robot configurations such as Spot and Stretch. GPT-4 generates complex multi-stage task instructions from scene and robot information. Habitat's navigation stack generates expert trajectories.

The platform also performs backward data generation: complex trajectories are split into step-level VLN segments such as move forward, turn left, turn right, and bypass forward. RAM annotations and GPT-4 prompts produce fine-grained instructions for those segments.

### LHPR-VLN benchmark

LHPR-VLN contains 3,260 multi-stage tasks over 216 scenes. The average task has 150.95 action steps and instruction length 18.17. Tasks contain 2 to 4 subtasks; the paper reports 39.0% with 2 subtasks, 52.4% with 3, and 8.6% with 4. Spot and Stretch configurations are roughly balanced.

The basic task format is like "find something somewhere, take it to something somewhere, then ...". Each subtask succeeds when the agent stops within 1 m geodesic distance of the target and the target is inside a 60-degree horizontal field of view.

### Metrics

Traditional SR/SPL are harsh in long-horizon tasks because one early mistake can zero out the entire episode. The paper adds:

- **ISR**: independent subtask success rate.
- **CSR**: conditional success rate that accounts for sequential dependency between subtasks.
- **CGT**: CSR weighted by ground-truth path difficulty.
- **TAR**: target approach rate, used as an NE-based diagnostic when success is very low.

### MGDM

MGDM follows a VLN model pipeline with three-view observations: left, front, and right. It uses a frozen EVA-CLIP ViT visual encoder, a transformer for multi-view fusion, and Vicuna-7B as the language model.

The key addition is memory:

- CoT feedback periodically asks GPT-4 to reason over instruction, current observation, and history.
- Short-term memory stores temporally ordered observation encodings.
- When memory grows too long, a pooling-based forgetting/blurring operation merges adjacent memory elements chosen by entropy over confidence scores.
- Long-term memory retrieves relevant observation-action pairs from the dataset and weights the current action decision.

## Results

The benchmark is difficult. On 2-3 subtask LH-VLN tasks, Random, GLM-4v prompting, NaviLLM, GPT-4+NaviLLM, and MGDM all have 0 SR/ISR/CSR/CGT, although MGDM reduces navigation error to 3.54 versus 12-15 for several baselines.

On 3-4 subtask tasks, all methods still have 0 full-task SR, but MGDM achieves the best diagnostic metrics:

| Method | NE down | ISR up | CSR up | CGT up |
|---|---:|---:|---:|---:|
| NaviLLM finetuned | 9.79 | 3.54 | 2.53 | 5.24 |
| GPT-4 + NaviLLM | 10.00 | 4.37 | 2.91 | 5.23 |
| MGDM | **1.23** | **4.69** | **3.30** | **5.83** |

The authors interpret this as showing that existing VLN agents fail at full long-horizon completion, but memory and CoT help them approach targets and complete some subtasks.

In step-by-step LH-VLN, NaviLLM is the only listed method with nonzero SR, 6.67, but MGDM has the best OSR, 26.92, and lowest NE, 1.70. The paper explicitly notes MGDM struggles to decide when the goal has been achieved: it gets close but often fails to stop correctly.

The ablation table supports the memory claim. Removing adaptive memory, long-term memory, or CoT hurts MGDM; the full model has NE 1.23, ISR 4.69, CSR 3.30, and CGT 5.83.

## Limitations

Absolute success remains extremely low. Even the proposed MGDM has 0 full-task SR in the main LH-VLN comparisons. The reported gains are mostly in navigation error and subtask-level metrics.

The data generation pipeline relies heavily on GPT-4 and simulator expert trajectories. The method also uses GPT-4 for CoT feedback, so the benchmark and model are not cleanly separated from proprietary LLM capability.

The paper's own analysis identifies a major stopping problem: MGDM can approach targets but fails to reliably decide when a subtask is complete.

## Open questions

- Can long-horizon VLN models achieve nonzero full-task SR without privileged decomposition or oracle-like feedback?
- What stopping/verification mechanism would turn MGDM's low NE into actual success?
- Are ISR/CSR/CGT predictive of real robot long-horizon task completion?

## My take

This paper is valuable less because MGDM solves long-horizon VLN and more because the benchmark makes the failure obvious. A 0 full-task SR table can be more informative than a polished leaderboard: it says current VLN agents are not yet long-horizon task executors.

The memory design connects to older history-aware VLN work, but the task pressure is different. HAMT-style memory helps with longer trajectories; LHPR-VLN asks whether memory can preserve task state across logically linked subtasks.

## Related

- [[history-aware-multimodal-transformer-vision-language]]: HAMT established explicit history encoding for VLN; MGDM revisits memory under much longer multi-stage tasks and adds blurring/retrieval.
- [[memonav-working-memory-model-visual-navigation]]: Both use cognitively motivated short/long-term memory. MemoNav focuses on visual navigation with topological memory; MGDM targets language-conditioned multi-stage VLN.
- [[pokegym-long-horizon-benchmark]]: Both are long-horizon embodied benchmarks. LHPR-VLN is simulator/robot-navigation oriented; PokeGym is a pure-visual 3D game benchmark with automated memory-scan evaluation.
