---
slug: fsunav-fast-safe-universal-navigation
title: "FSUNav: A Cerebrum-Cerebellum Architecture for Fast, Safe, and Universal Zero-Shot Goal-Oriented Navigation"
arxiv_id: 2604.03139
s2_id: "b5db64f379b80eb7d547d132eef9aad2133c0481"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 0
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [zero-shot-navigation, objectnav, open-vocabulary, vlm, local-planning, cross-embodiment]
key_concepts: [vlm-as-brain, omni-modal-goal-conditioning, open-vocabulary-perception]
related_papers: [unigoal-towards-universal-zero-shot-goal, vlfm-vision-language-frontier-maps-zero, sg-nav-online-3d-scene-graph, cognav-cognitive-process-modeling-object-goal]
cited_by: []
---

# FSUNav: Fast, Safe, and Universal Navigation

## Problem

FSUNav targets zero-shot goal-oriented navigation across heterogeneous robots, goal modalities, and semantic vocabularies. The paper frames four bottlenecks in existing vision-language navigation systems:

1. different robot embodiments usually need separate low-level controllers,
2. VLM/LLM reasoning is too slow to run at the same rate as collision avoidance,
3. open-vocabulary semantic goals require flexible perception and verification, and
4. universal goal navigation must handle object category, instance image, text target, and open-vocabulary goals without task-specific fine-tuning.

The paper evaluates the high-level navigation system on Object Navigation (ON), Instance Image Navigation (IIN), Target Navigation (TN), and Open-Vocabulary (OV) navigation in MP3D/HM3D-style benchmarks, then shows a real Unitree Go2 deployment.

## Key idea

FSUNav splits navigation into a fast "cerebellum" and a semantic "cerebrum":

- **Cerebellum**: a high-frequency DRL local planner for real-time obstacle avoidance and cross-platform motion execution.
- **Cerebrum**: a VLM-centered high-level system for semantic parsing, map-level target selection, scene-graph reasoning, and verification.

This is the paper's core design move: the VLM does not directly drive every low-level action. It reasons at the semantic/waypoint layer, while a learned local planner handles embodiment-specific collision-safe motion.

## Method

### Cerebellum local planner

The low-level module receives robot pose, goal direction, velocity, and dynamic local obstacle observations. The paper represents the robot as a configurable cuboid with dimensions such as front length, rear length, and width, then encodes obstacle points with angular features, inverse distance, and robot-size information.

The local planner uses a PointNet-style obstacle encoder and Soft Actor-Critic training. A curriculum varies robot dimensions and scenario difficulty so one planner can transfer across wheeled, quadruped, and humanoid platforms. This part is not "training-free"; it is a trained DRL controller intended to run fast and handle embodiment differences.

### Cerebrum semantic stack

The Cerebrum has three layers around a unified VLM:

1. **Semantic Layer** parses a multimodal target profile such as core category, attributes, and contextual relations. It also performs open-vocabulary grounding from RGB observations and projects detections into 3D semantic nodes.
2. **Spatial Layer** maintains a BEV map with free, occupied, and unknown cells. When the target is not visible, it combines VLM-generated semantic waypoints with geometric frontier utility:

```
J(f) = I(f) / (D(p_t, f) + epsilon) * M_vis(f)
```

3. **Rule Layer** manages global scene verification, local instance identification, cooldown rules, and semantic scene-graph updates.

The paper reports using Qwen3-VL-32B-Instruct through Ollama in simulation, with RGB-D observations in Habitat. The physical Unitree Go2 setup uses a RealSense D455 and also adds Livox Mid-360 LiDAR for a stable BEV map and real-time obstacle avoidance.

## Results

FSUNav Cerebrum reports strong zero-shot numbers across tasks:

| Task / dataset | SR | SPL |
|---|---:|---:|
| ObjectNav, MP3D | 48.75 | 26.93 |
| ObjectNav, HM3D | 76.20 | 40.49 |
| Instance Image Nav, HM3D | 72.60 | 34.88 |
| Target Nav, HM3D | 39.80 | 21.58 |
| Open-vocabulary Nav, HM3D | 56.87 | 32.59 |

The paper compares against task-specific methods, training-free methods, and universal methods. In its table, FSUNav is the only listed method marked as both training-free and universal, but that label applies to the high-level Cerebrum navigation stack; the Cerebellum local planner is trained with DRL.

Against nearby baselines, the reported HM3D ObjectNav result is higher than CogNav's 72.5 SR / 26.2 SPL and UniGoal's 54.5 SR / 25.1 SPL. On Target Navigation, FSUNav's 39.8 SR / 21.58 SPL is much higher than UniGoal's 20.2 SR / 11.4 SPL.

### Real robot

The real-world section demonstrates a Unitree Go2 EDU quadruped navigating to the open-vocabulary target "umbrella" at up to 0.6 m/s while avoiding dynamic obstacles. The paper presents this as evidence that the Cerebrum/Cerebellum split can balance semantic goal finding with high-speed safe control.

## Limitations

The real-world evidence is still narrow. The paper describes the Unitree Go2 umbrella task in detail, while humanoid G1 and wheeled-robot experiments are stated as planned for later versions.

The system also depends on several heavyweight components: a large VLM for semantic reasoning, BEV mapping, depth/pose estimation, and LiDAR-assisted local safety in the physical setup. The reported results do not isolate how much each module contributes, and the paper does not provide a detailed real-world success table comparable to the simulation benchmarks.

## Open questions

- How much of the gain comes from VLM semantic waypointing versus the rule-layer verification logic?
- Can the trained local planner truly remain universal as robot morphology and dynamics move farther from the curriculum?
- What is the end-to-end latency of the full Cerebrum stack under onboard-only compute?

## My take

FSUNav is useful because it separates two things that often get blurred in "VLM navigation" papers. Semantic goal interpretation can be slow and deliberative; collision avoidance cannot. The cerebrum/cerebellum split is a practical architecture for that mismatch.

The strongest conceptual connection in this wiki is to [[unigoal-towards-universal-zero-shot-goal]]. UniGoal unifies goal types with graph matching; FSUNav unifies goal types with a VLM semantic stack plus a fast universal local planner. FSUNav is less elegant representationally, but more explicit about real-time control and cross-embodiment deployment.

## Related

- [[unigoal-towards-universal-zero-shot-goal]]: Both target universal zero-shot goal-oriented navigation. UniGoal uses goal/scene graph matching; FSUNav uses a VLM Cerebrum with semantic, spatial, and rule layers plus a trained local planner.
- [[vlfm-vision-language-frontier-maps-zero]]: VLFM uses zero-shot language-grounded frontier maps for ObjectNav. FSUNav adds multimodal goal parsing, verification rules, and a separate real-time local planner.
- [[sg-nav-online-3d-scene-graph]]: FSUNav's Rule Layer includes semantic scene-graph construction, but the scene graph is one component in a broader VLM-control architecture rather than the main representation.
- [[cognav-cognitive-process-modeling-object-goal]]: CogNav uses LLM-driven cognitive state modeling for ObjectNav. FSUNav uses a layered VLM controller and focuses more on universal goal types and robot embodiment.
