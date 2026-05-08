---
slug: reasonnavi-global-map-reasoning
title: ReasonNavi: Global Map Reasoning
arxiv_id: 2602.15864
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [zero-shot-navigation, global-map-reasoning, objectnav, imagenav, textnav, MLLM, deterministic-planning]
key_concepts: [global-map-reasoning, omni-modal-goal-conditioning, open-vocabulary-perception]
related_papers: [vlfm-vision-language-frontier-maps-zero, sg-nav-online-3d-scene-graph, unigoal-towards-universal-zero-shot-goal, fsunav-fast-safe-universal-navigation]
cited_by: []
---

# ReasonNavi: Global Map Reasoning

## Problem

ReasonNavi studies zero-shot goal-oriented navigation with access to a top-down map. It unifies three goal types:

- Object-goal Navigation: target is an object category.
- Instance-Image-goal Navigation: target is specified by an image.
- Text-goal Navigation: target is described in language.

The paper argues that many embodied agents act from partial egocentric observations and therefore explore inefficiently. MLLMs can reason semantically over maps, but they are poor at directly predicting precise continuous coordinates or low-level control.

## Key idea

ReasonNavi decomposes navigation into **reason globally, then act locally**.

Instead of asking an MLLM to output a coordinate, it turns the map into a discrete reasoning problem. It segments rooms, samples candidate navigable nodes, asks an MLLM to choose the room and then the node most consistent with the goal, and finally hands the selected point to deterministic planners for execution.

The important design choice is respecting what MLLMs are good at: semantic and commonsense reasoning over discrete visual choices. The method avoids using the MLLM as a continuous controller.

## Method

The framework has three main pieces.

**1. Hierarchical global reasoning**

The input map is processed into a binary wall mask. Rooms/regions are segmented using Euclidean Distance Transform seeds and Watershed, then small regions are merged. The MLLM receives an annotated map and selects the most likely target room.

Within the selected room, ReasonNavi samples candidate nodes using Poisson Disk Sampling over navigable space. The MLLM receives cropped room maps with numbered candidate nodes and selects the most plausible node. This selected node becomes the global target coordinate.

For instance-image goals, the goal image is included in the prompt. For object and text goals, the prompt uses the target category or textual description.

**2. Deterministic local navigation**

The local controller maintains an online occupancy map updated from RGB-D observations. A* replans periodically toward the global target, using distance-to-wall information as a cost for safer routes. A short-term waypoint is sent to VFH* for reactive collision avoidance. If the target point or waypoint becomes occupied as the map updates, it is relocated to a valid nearby position.

**3. Target verification**

Near the selected point, the agent checks for the target using pretrained object detection. If it fails, it moves closer and eventually performs a 360 degree scan. Once detected, MobileSAM segments the object, depth points are back-projected to localize the object centroid, and the robot navigates to that centroid before stopping.

The paper also adds a model ensemble strategy: two MLLMs independently propose global targets, and a discriminator MLLM chooses the more plausible one. In the experiments, Seed-1.6-thinking and Gemini-2.5-Pro are used as reasoning models, with GPT-5 as discriminator.

## Results

Experiments use Habitat-Sim, maximum 500 steps, 0.25 m forward steps, 30 degree rotations, and 1 m success threshold. The paper evaluates on HM3D challenge benchmarks for ObjNav, ImageNav, and TextNav.

Main results:

| Task | ReasonNavi | Notable comparison |
|------|------------|--------------------|
| ObjNav | 57.9 SR / 31.4 SPL | Higher SPL than VLFM's 30.4 and higher SR than UniGoal's 54.5 |
| ImageNav | 47.8 SR / 30.4 SPL | Lower SR than UniGoal's 60.2 but higher SPL than all compared methods |
| TextNav | 38.8 SR / 24.3 SPL | Much higher than UniGoal's 20.2 / 11.4 and GOAT's 17.0 / 8.8 |

The ImageNav result is nuanced: ReasonNavi sacrifices some success rate relative to specialized image matching, because it keeps a unified detector/verification stack, but it produces more efficient successful paths.

Ablation on HM3D ObjNav shows why the discrete hierarchical selection matters:

| Selection method | SR | SPL |
|------------------|----|-----|
| Direct coordinate prediction | 12.3 | 6.13 |
| Single-stage selection | 44.5 | 23.1 |
| Multi-stage selection | 55.1 | 29.6 |

Reasoning-model ablation shows that stronger MLLMs matter:

| Reasoning MLLM | ObjNav SR/SPL | ImageNav SR/SPL | TextNav SR/SPL |
|----------------|---------------|-----------------|----------------|
| Qwen2.5-7B-VL | 41.3 / 21.2 | 22.8 / 14.3 | 17.0 / 10.1 |
| Seed-1.6-Thinking | 55.1 / 29.6 | 40.2 / 25.2 | 30.1 / 19.0 |
| Gemini-2.5-Pro | 55.8 / 29.1 | 40.7 / 25.6 | 37.2 / 22.8 |
| Ensemble | 57.9 / 31.4 | 47.8 / 30.4 | 38.8 / 24.3 |

## Limitations

ReasonNavi assumes access to a global top-down map and pose localization within that map. This is a different setting from pure exploration methods that must build almost everything from egocentric observations.

The method also relies on several external components: MLLMs for reasoning, object detection for verification, MobileSAM for segmentation, RGB-D mapping, A*, and VFH*. Its strength is modularity, but failures can come from any component.

The global reasoning results likely improve as foundation models improve, but that also means the method's performance is tied to proprietary or large-scale MLLM quality. The paper's best model ensemble uses strong contemporary models rather than a small local model alone.

## My take

ReasonNavi is a clean counterpoint to reactive frontier systems. If a map is available, do not ask the agent to rediscover what the map already says. Ask the MLLM to make a discrete semantic choice over rooms and candidate nodes, then let classical planners do the precise motion.

The strongest evidence is the coordinate-prediction ablation. It shows the trap very clearly: MLLMs can reason spatially, but asking them for exact coordinates is the wrong interface.

## Related

- [[vlfm-vision-language-frontier-maps-zero]]: VLFM is a zero-shot frontier method that explores from partial observations. ReasonNavi uses a global map first and therefore aims for more direct paths.
- [[sg-nav-online-3d-scene-graph]]: SG-Nav reasons over online semantic scene graphs. ReasonNavi reasons over a top-down map with room and node annotations, then uses object detection only for final verification.
- [[unigoal-towards-universal-zero-shot-goal]]: Both unify object, image, and text goals. UniGoal uses graph matching; ReasonNavi uses hierarchical MLLM map reasoning plus deterministic planning.
- [[fsunav-fast-safe-universal-navigation]]: Both are universal zero-shot navigation systems with modular perception/control. ReasonNavi is more map-first; FSUNav emphasizes a VLM semantic stack and universal local planner.
- [[global-map-reasoning]]: Concept page for the paper's core abstraction.
