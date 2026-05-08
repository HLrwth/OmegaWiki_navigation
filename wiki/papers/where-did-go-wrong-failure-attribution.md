---
slug: where-did-go-wrong-failure-attribution
title: Where Did It Go Wrong? Capability-Oriented Failure Attribution for Vision-and-Language Navigation Agents
arxiv_id: 2604.25161
s2_id: "1ecb39fba5c71366114642622bafa37c789694eb"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 0
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [testing, failure-attribution, vln, embodied-agent, safety]
key_concepts:
  - capability-oriented-failure-attribution
  - long-horizon-vln
related_papers:
  - navitrace-evaluating-embodied-navigation
  - towards-long-horizon-vln
cited_by: []
---

# Where Did It Go Wrong? Capability-Oriented Failure Attribution for Vision-and-Language Navigation Agents

## Problem

The paper studies testing for VLN agents, not a new navigation policy. Its core problem is that embodied navigation failures are usually system-level symptoms produced by multiple interacting capabilities: perception, memory, planning, and decision-making. A wrong landmark detection can poison memory, change the planned route, and eventually cause a bad action, so a final failure does not by itself reveal where the root cause began.

Existing fuzzing or test-generation methods can find failed episodes, but the paper argues that they do not give developers a capability-level diagnosis. For safety-critical embodied agents, the useful question is not just "did it fail?" but "which capability first caused the failure?"

## Key idea

The proposed method, **CanTest**, is a capability-oriented testing framework for VLN agents. It combines:

1. Adaptive test-case generation from HM3D room/object assets.
2. Capability-specific oracles for perception, memory, planning, and decision errors.
3. Counterfactual failure attribution to identify the earliest failure-inducing capability error.
4. Feedback that uses both task failure and capability attribution to guide the next generation of tests.

The key technical distinction is that CanTest does not treat the agent as a black-box monolith. It constructs expected outputs for intermediate capabilities, compares them with the agent's actual outputs, and intervenes on detected errors to decide whether they caused the final failure.

## Method

CanTest maintains a seed corpus of VLN test cases, where each test case is a generated navigation instruction. HM3D scenes provide room and object annotations; an LLM uses these assets to create instructions. During iterative test generation, CanTest selects seeds according to feedback score and mutates them with two operators:

- **Mild mutation:** small semantic edits that preserve failure-relevant structure.
- **Aggressive mutation:** larger edits that explore new trajectories and conditions.

The paper defines four capability oracles:

- **Perception oracle:** compares the agent's visual annotations and bounding boxes with RAM/expert annotations using language similarity and weighted IoU.
- **Memory oracle:** compares the agent's current memory against visual annotations collected along the historical route.
- **Planning oracle:** compares the agent's planned route against a near-optimal expert route using normalized DTW.
- **Decision oracle:** compares the executed action against the planned action.

After an episode fails, CanTest first detects capability errors with these oracles. Because not every error is causal, it then performs counterfactual reasoning: replace a suspected erroneous capability output with the oracle output, roll out the rest of the trajectory, and check whether the episode succeeds. If the intervention repairs the failure, that error is failure-inducing. When multiple such errors exist, the earliest one is treated as the failure-source error and its capability as the failure-source capability.

The final feedback score combines failure-oriented feedback with capability-oriented feedback, adaptively weighting under-covered capabilities so test generation does not collapse onto only one failure mode.

## Results

The evaluation runs in Habitat3 and tests three VLN models: ApexNav, MGDM, and Mem2Ego. Baselines are Random, BehAVExplor, and VLATest. The paper reports that CanTest discovers more failed cases than all baselines, with a 23.34% to 33.70% improvement over the strongest baseline, VLATest, in final discovered failures.

For capability-oriented failures, CanTest also finds the most cases for every capability/model pair. Examples from the table:

| Capability | ApexNav | MGDM | Mem2Ego |
|------------|---------|------|---------|
| Perception | 72.2 | 74.7 | 61.4 |
| Memory | 66.3 | 56.1 | 42.8 |
| Planning | 52.5 | 49.3 | 66.1 |
| Decision | 59.5 | 64.7 | 63.4 |

The oracle-fidelity test is important: CanTest repairs failed episodes by replacing the failure-source capability output with the oracle output. Repair rates range from 81.30% to 96.69%, with upstream perception/memory/planning errors harder to repair than downstream decision errors. Ablations show both failure-oriented and capability-oriented feedback contribute to finding more failures.

## Limitations

The paper explicitly depends on expert signals to construct the oracles: near-optimal routes, semantic labels, and/or perception annotations. In Habitat3 this is available, but real-world deployment would require human-in-the-loop labels, learned surrogate oracles, demonstrations, safety monitors, or other weak expert signals.

The evaluation is simulation-only. The authors argue that the oracle-intervention idea should transfer, but the concrete oracle designs need sim-to-real adaptation, especially under sensor noise, partial maps, dynamic scenes, and imperfect semantic supervision.

## My take

This is a useful diagnostic counterpart to the navigation-policy papers in the wiki. Many VLN systems now add memory, maps, VLMs, and planners, which makes failures more opaque. CanTest gives a vocabulary for asking whether a bad episode came from perception, memory, planning, or final action selection.

The counterfactual-intervention step is the strongest idea: capability error detection alone is not enough, because non-causal errors are common in long episodes. The paper's earliest-failure-inducing-error rule is a practical way to turn tangled trajectory failures into actionable debugging labels.

## Related

- [[navitrace-evaluating-embodied-navigation]] is another diagnostic/evaluation-oriented paper in this wiki, but CanTest is more specifically about capability-level failure attribution through oracles and counterfactual repair.
- [[towards-long-horizon-vln]] motivates why subtask and memory diagnostics matter in long episodes; CanTest adds a testing framework for attributing failures to concrete capabilities.
