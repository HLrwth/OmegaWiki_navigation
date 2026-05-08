---
slug: drive-nav-directional-reasoning
title: DRIVE-Nav: Directional Reasoning
arxiv_id: 2603.28691
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [objectnav, open-vocabulary, frontier-exploration, directional-reasoning, SAM3, Qwen3-VL, real-robot]
key_concepts: [direction-level-frontier-reasoning, open-vocabulary-perception]
related_papers: [vlfm-vision-language-frontier-maps-zero, msgnav-3d-scene-graphs, sg-nav-online-3d-scene-graph, unigoal-towards-universal-zero-shot-goal]
cited_by: []
---

# DRIVE-Nav: Directional Reasoning

## Problem

DRIVE-Nav studies zero-shot open-vocabulary ObjectNav in unknown environments. The agent has RGB-D observations and odometry, must find an object category or language-specified target, and cannot rely on task-specific training.

The paper's critique is very specific: many frontier-based zero-shot systems reason over dense frontier points. In incomplete maps, those points are unstable, fragmented, and repeatedly reconsidered as the map grows. This creates unstable route selection, revisits, redundant in-place rotations, and longer paths.

## Key idea

The key idea is to reason over **persistent directions** instead of raw frontier points.

At a junction, humans do not usually compare every frontier cell. They compare exits or branches: left corridor, forward doorway, right passage. DRIVE-Nav makes this abstraction explicit. It converts frontier points into direction identities induced by reachable paths, tracks those directions over time, associates each direction with representative views, and lets a VLM choose among directions rather than among many frontier points.

This direction abstraction is then reused for semantic grounding. If Qwen3-VL believes a target may lie along a direction, the system asks it for target-specific appearance/context cues and feeds those cues into SAM3 prompt enrichment, followed by cross-frame verification.

## Method

The pipeline is a closed action-update loop:

1. Update obstacle, traversable, and explored maps from RGB-D.
2. Extract frontier waypoints on the boundary between explored and unexplored free space.
3. Convert frontier waypoints into path-induced direction candidates.
4. Track persistent direction identities over time.
5. Maintain representative RGB views for each direction.
6. Use Qwen3-VL to select the target-relevant exploration direction.
7. Use direction-guided prompt enrichment with SAM3 for target segmentation.
8. Verify candidate detections across multiple approach frames before writing them into the object map.

The direction extraction is grounded in weighted Fast Marching Method (FMM) paths. For each frontier `g`, the method solves an Eikonal travel-time field over traversable space and backtracks a feasible path. The local direction is defined by the first intersection between that path and a circle around the robot. Its bearing describes how the robot would leave the current local free space.

The propagation speed combines:

- an obstacle penalty, slowing paths near walls and clutter,
- a Voronoi/centerline preference, favoring geometrically centered routes.

Frame-wise bearings are clustered by circular angle gaps, using a 45 degree split threshold. The resulting direction clusters are associated over time using frontier-set overlap and bearing similarity. This temporal tracking prevents the agent from treating the same physical branch as a new option after revisits or map deformation.

The inspection policy is also part of the method. Rather than doing full 360 degree scans at every decision point, DRIVE-Nav inspects the forward 240 degree range because directions behind the robot were already inspected earlier. This is meant to keep the benefits of direction-aware VLM reasoning while avoiding rotation overhead.

For target grounding, Qwen3-VL generates enriched target descriptions, SAM3 produces masks, and a three-frame Qwen3-VL verifier accepts or rejects candidates during normal approach. Rejected detections are stored as failed-position memory to suppress repeated false positives.

## Results

The paper evaluates in Habitat on HM3D-OVON, HM3Dv2, and MP3D. It reports SR and SPL, and additionally analyzes average executed steps because in-place rotations can dominate navigation cost.

Main benchmark results:

| Benchmark | DRIVE-Nav result | Main comparison in paper |
|-----------|------------------|--------------------------|
| HM3D-OVON | 50.2 SR / 32.6 SPL | +1.9 SR and +5.6 SPL over MSGNav |
| HM3Dv2 | 72.4 SR / 41.3 SPL | Best SPL; exceeds ApexNav by +3.3 SPL and VLFM by +8.8 SPL |
| MP3D | 41.8 SR / 22.6 SPL | Best overall; +4.8 SPL over ApexNav and +6.6 SPL over SG-Nav |

The analytical step-count study focuses on successful long episodes with start-goal distance above 10 m. DRIVE-Nav averages 133.4 steps, compared with 163.5 for VLFM, 164.8 for a nearest-edge-point greedy policy, and 222.1 for a 360 degree direction-inspection variant. This supports the paper's claim that direction-level reasoning is not just more semantic, but more action-efficient.

Ablations on HM3D-OVON show that all core pieces matter:

| Variant | SR | SPL |
|---------|----|-----|
| Frontier baseline | 42.1 | 22.4 |
| + directional reasoning | 46.3 | 27.5 |
| + prompt enrichment | 48.0 | 28.9 |
| + verification | 48.8 | 30.8 |
| Full DRIVE-Nav | 50.2 | 32.6 |

The paper also reports real-world deployment on a Unitree G1 humanoid robot with a RealSense D455 on a head-mounted servo gimbal, FAST-LIO2 for LiDAR-IMU pose estimation, and offboard Qwen3-VL/SAM3 processing. Five target categories are tested: toilet, elevator, plant, fire extinguisher, and vending machine. All five trials are reported successful.

## Limitations

The conclusion explicitly points to dynamic scenes and long-horizon episodic memory as future work. That is a fair limitation: persistent directions reduce local frontier churn, but they are not a general memory system for revisitation-aware planning across very long tasks.

The method also depends on several strong components: RGB-D mapping, odometry/pose estimation, Qwen3-VL, SAM3, and cross-frame verification. The real-world test is encouraging but small: five trials on one humanoid setup, with offboard computation.

A more subtle limitation is that the direction abstraction assumes frontier structure can be compressed into stable exits/branches. This should work well in corridor/room layouts, but may be weaker in open areas where "directions" are less discrete.

## My take

DRIVE-Nav is a nice conceptual cleanup of the frontier-VLM family. VLFM-like systems ask "which frontier point is promising?" DRIVE-Nav asks "which persistent exit should I inspect and follow?" That is a better unit of reasoning for a VLM and a better unit of action for a robot.

The best part is the connection between geometry and semantics: weighted FMM creates stable direction candidates; VLM inspection gives semantic preference; SAM3 grounding and cross-frame verification handle the target. It is modular, but the modules talk to each other through direction identities rather than isolated scores.

## Related

- [[vlfm-vision-language-frontier-maps-zero]]: Direct contrast. VLFM scores frontiers with a VLM; DRIVE-Nav abstracts frontiers into persistent directions and reports much lower step cost in its analytical comparison.
- [[msgnav-3d-scene-graphs]]: DRIVE-Nav compares against MSGNav on HM3D-OVON. MSGNav uses multimodal 3D scene graphs; DRIVE-Nav keeps a frontier/direction exploration loop and focuses on action-efficient inspection plus cross-frame verification.
- [[sg-nav-online-3d-scene-graph]]: SG-Nav reasons over online scene-graph structure for ObjectNav. DRIVE-Nav reasons over persistent geometric directions, then uses VLM/SAM3 perception to ground targets.
- [[unigoal-towards-universal-zero-shot-goal]]: UniGoal unifies goal types through graph matching. DRIVE-Nav is narrower, focusing on open-vocabulary ObjectNav efficiency under frontier uncertainty.
- [[direction-level-frontier-reasoning]]: Concept page for the paper's main abstraction.
