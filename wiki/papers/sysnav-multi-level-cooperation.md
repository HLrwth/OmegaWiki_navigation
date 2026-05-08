---
slug: sysnav-multi-level-cooperation
title: SysNav: Multi-Level Cooperation
arxiv_id: 2603.06914
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [objectnav, vlm, scene-graph, hierarchical-planning, real-robot]
key_concepts:
  - multi-level-objectnav-system
  - scene-graph
  - topological-map
related_papers:
  - vlfm-vision-language-frontier-maps-zero
  - sg-nav-online-3d-scene-graph
  - deployable-embodied-vln-system
cited_by: []
---

# SysNav: Multi-Level Cooperation

## Problem

SysNav targets real-world ObjectNav, not the fixed-graph VLN setting. The paper frames ObjectNav as a system problem: an agent must interpret a semantic target, explore a large unknown building, choose which rooms to search, stop once the target is found, and still run on different robot bodies with different low-level locomotion stacks.

The authors argue that strong VLM semantics alone are insufficient for deployment. A VLM can help decide which room is promising, but asking it to directly control exploration or motion makes the system brittle, slow, and embodiment-specific. The paper therefore studies how to split ObjectNav into semantic reasoning, navigation planning, and base autonomy so that each layer uses the tool that fits it.

## Key idea

SysNav is a three-level ObjectNav system:

1. **High level: semantic scene representation plus VLM guidance.** The robot builds a structured graph of rooms, viewpoints, and detected objects. The VLM is queried for semantic decisions that require commonsense, such as whether a newly found room is more likely to contain the target.
2. **Mid level: hierarchical room-based navigation.** Rooms are the main semantic planning units. Within a room, classical exploration handles coverage; across rooms, the VLM selects which room to prioritize.
3. **Low level: embodiment-specific base autonomy.** Waypoint following, obstacle avoidance, and traversability are handled by the robot's own locomotion stack.

The important design move is restraint: the VLM is not the whole policy. It is reserved for room-level semantic choices, while mapping, coverage planning, and motion control remain explicit robotics modules.

## Method

SysNav's map is a heterogeneous graph with three node types:

- **Room nodes** are extracted from the LiDAR point cloud by detecting walls, dilating wall cells, and finding connected navigable components.
- **Viewpoint nodes** are representative robot poses with coverage regions and panoramic images. A new viewpoint is added only when it covers enough previously unseen area.
- **Object nodes** come from YOLOv8x-worldv2 and SAM2.1 masks, lifted into 3D using LiDAR and robot pose. Each object stores category, detector confidence, point cloud, 3D bounding box, best-view image, and VLM-derived attributes when the instruction requires them.

The graph has room-room, room-viewpoint, room-object, viewpoint-object, and optional object-object edges. Object-object edges are not exhaustively predicted; SysNav adds them only when the query contains a spatial relation constraint, then asks the VLM to inspect shared visible viewpoints to verify the relation.

At the mid level, SysNav separates two decisions:

- **In-room exploration:** a TARE-like planner samples local and global viewpoints, scores surface coverage, solves a traveling-salesman-style ordering problem, and replans in a rolling window.
- **Cross-room navigation:** the VLM is queried only at room transitions. In "early-stop" mode, it decides whether a newly discovered room is promising enough to interrupt exploration of the current room. In "room-query" mode, after the current room has been searched unsuccessfully, it picks the next uncovered room from the graph, trajectory history, room attributes, observed objects, and goal.

The low-level layer translates waypoints into platform-specific commands. The paper deploys the same high/mid-level SysNav stack on a custom wheeled/Mecanum robot, a Unitree Go2 quadruped, and a Unitree G1 humanoid, while leaving each platform's base controller responsible for terrain and collision handling.

## Results

The paper reports both real-world and simulation results.

**Real world.** SysNav is evaluated across 190 real-world episodes, including 112 quantitative episodes on the wheeled platform and qualitative cross-embodiment demonstrations on Go2 and G1. Against VLFM and InstructNav-style baselines, SysNav obtains much higher success:

| Difficulty | VLFM SR / SPT / AT | Instruct SR / SPT / AT | SysNav SR / SPT / AT |
|------------|--------------------|-------------------------|----------------------|
| Easy | 58.3 / 40.3 / 52.1 | 45.8 / 29.5 / 67.4 | **100.0 / 83.8 / 29.1** |
| Medium | 47.5 / 34.4 / 75.3 | 55.0 / 27.8 / 84.6 | **97.5 / 67.9 / 72.8** |
| Hard | 25.6 / 12.9 / 97.4 | 37.2 / 20.7 / 103.4 | **98.3 / 71.8 / 67.6** |

The hard setting is the most revealing: SysNav's room-level semantic control avoids much of the aimless frontier wandering that hurts pure exploration systems.

**Simulation.** Across 8,195 episodes on four benchmarks, SysNav is also competitive or best on success:

- HM3D-v1: 63.7 SR / 30.5 SPL. ApexNav has slightly higher SPL, but lower SR.
- HM3D-v2: 80.8 SR / 37.2 SPL. ApexNav again has slightly higher SPL, but lower SR.
- MP3D: 50.7 SR / 18.1 SPL, best among reported methods.
- HM3D-OVON: 54.9 SR / 26.1 SPL, ahead of VLFM and MTU3D in the table.

## Limitations

The paper's main strength is also its limitation: SysNav is a full system with many specialized modules, so the contribution is harder to isolate than a single learned model. Performance depends on LiDAR mapping, detector/segmenter quality, VLM room judgments, and the base autonomy stack all working together.

The cross-embodiment claim is deployment-oriented rather than fully controlled: the paper demonstrates the stack across wheeled, quadruped, and humanoid platforms, but the main quantitative real-world evaluation is on the wheeled robot. The system also assumes enough sensing and compute for panoramic vision, LiDAR mapping, SAM-style segmentation, and VLM calls.

## My take

SysNav is useful in this wiki because it shows a different route from the GNM/ViNT style of end-to-end cross-embodiment navigation. Instead of learning one policy across bodies, it preserves explicit robotics structure and makes embodiment independence a systems boundary: semantic planning above, locomotion below.

The paper is also a good modern example of a hybrid representation. It is not just a scene graph paper and not just a topological-map paper; it uses a room-viewpoint-object graph where room topology supports routing and object evidence supports semantic ObjectNav decisions.

## Related

- [[vlfm-vision-language-frontier-maps-zero]] also uses vision-language models for open-vocabulary ObjectNav, but SysNav narrows VLM use to room-level guidance and keeps in-room exploration classical.
- [[sg-nav-online-3d-scene-graph]] emphasizes online 3D scene-graph construction for ObjectNav; SysNav adds room-level exploration control and real-robot cross-embodiment deployment.
- [[deployable-embodied-vln-system]] also argues for deployable modular navigation with structured memory, but HiCo-Nav focuses on VLN/frontier selection whereas SysNav is built around ObjectNav and room-level semantic search.
