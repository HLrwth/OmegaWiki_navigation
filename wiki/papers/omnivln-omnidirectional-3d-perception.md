---
slug: omnivln-omnidirectional-3d-perception
title: OmniVLN: Omnidirectional 3D Perception
arxiv_id: 2603.17351
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [zero-shot-navigation, omnidirectional-perception, dynamic-scene-graph, LLM, aerial-robot, ground-robot]
key_concepts: [omnidirectional-dsg-reasoning, scene-graph, open-vocabulary-perception]
related_papers: [sg-nav-online-3d-scene-graph, hierarchical-open-vocabulary-3d-scene-graphs, msgnav-3d-scene-graphs, sayplan-grounding-large-language-models-using]
cited_by: []
---

# OmniVLN: Omnidirectional 3D Perception

## Problem

OmniVLN targets zero-shot language-guided navigation in real multi-room indoor environments for both aerial and ground robots.

The paper identifies two bottlenecks:

- narrow field-of-view sensing causes perception lag, repeated rotations, delayed target discovery, and fragmented topology;
- once perception becomes richer, naively prompting an LLM with dense maps or flat object lists creates token explosion and unstable reasoning.

## Key idea

OmniVLN combines omnidirectional 3D perception with a compact hierarchical reasoning interface.

The system fuses rotating LiDAR and panoramic vision into an online semantic 3D map, builds a five-layer Dynamic Scene Graph (DSG), then converts the global graph into an agent-centric 3D octant representation. A hierarchical prompting procedure lets the LLM reason from rooms to functional groups to objects without seeing every object as a flat list.

The important claim is: perceive broadly, but prompt selectively.

## Method

The method has three linked modules.

**1. Omnidirectional multimodal perception**

Rotating LiDAR is motion-compensated with LiDAR-Inertial Odometry, then fused with panoramic RGB. Open-vocabulary masks come from Grounded SAM and SAM2. Points are projected into the panoramic image using an equirectangular model, assigned semantic labels, and stabilized over multiple frames by majority voting.

**2. Online 3D Scene Graph construction**

The environment is represented as a five-layer hierarchical DSG:

- L1 Mesh: TSDF geometry,
- L2 Object: SAM-instantiated semantic objects,
- L3 Place: topological place nodes,
- L4 Room: macro-spatial clusters,
- L5 Building: root node.

Room partitioning uses persistent homology over the place graph, seeking stable plateaus in the 0-th Betti number. Edges are refined with geometric pruning and VLM verification for short-range relations.

**3. Hierarchical egocentric LLM reasoning**

The global DSG is transformed into an agent-centric 3D octant model. Nearby objects keep detailed instance descriptions; peripheral/distant regions are summarized at room or functional-group level. DSG-guided hierarchical chain-of-thought performs room filtering, orientation, functional-group inference, and object localization. An Actor-Critic loop validates symbolic navigation primitives such as room transition, heading adjustment, target approach, and stop commands before deterministic local planners execute them.

## Results

The paper evaluates spatial reasoning, token efficiency, navigation robustness, real-world deployment, and sensing completeness.

**Spatial referring accuracy**

In a real IoT lab with 44 test objects:

| Representation | View-independent | View-dependent | Overall |
|----------------|------------------|----------------|---------|
| Flat object list | 86.36% | 68.18% | 77.27% |
| Hierarchical DSG | 95.45% | 90.91% | 93.18% |

The largest gain is in view-dependent spatial reasoning (+22.73), where the flat list causes cross-room spatial hallucinations.

**Token efficiency**

On synthetic 4-room scenes with increasing object density, multi-resolution DSG prompting reduces cumulative tokens versus a flat list. Reductions range from almost no change in the easiest low-density focal case to 69.98% in the densest global-memory tier. The paper's abstract reports up to 61.7% token reduction in cluttered multi-room settings, while the detailed table shows even higher reduction in the synthetic D9 setting.

**Navigation success**

In the foveal tier, OmniVLN keeps 100% SR while the flat-list baseline drops to 80% in the densest D3 case. In the global-memory tier, the flat-list baseline degrades to 16% SR in D9, while OmniVLN maintains 80% SR. The paper describes this as an 11.68% navigation success improvement in its headline comparison, with larger gaps in the stress-test tiers.

**Latency and deployment**

In high-density scenes, average response time drops from 12.4 s to 3.8 s per decision compared with flat prompts. The system is deployed on aerial and ground platforms using FAST-LIO for localization, offboard LLM reasoning over WiFi, PX4/MINCO for aerial execution, and Unitree/FAR for quadruped execution.

**Omnidirectional sensing**

Under the same trajectory, rotating LiDAR instantiates 85 object nodes, while a fixed LiDAR setting instantiates 61. This supports the paper's claim that omnidirectional scanning reduces perception lag and improves scene-graph completeness.

## Limitations

The paper's quantitative navigation tests are partly synthetic/stress-test based, while real-world platform results are qualitative. The system also relies on several heavy components: rotating LiDAR, panoramic vision, Grounded SAM/SAM2, LIO, DSG construction, offboard LLM reasoning, and platform-specific planners.

The conclusion names dynamic environments as future work, especially pedestrian tracking and prediction inside the scene graph. Multi-agent air-ground collaboration is also left as a future direction.

## My take

OmniVLN is important for the scene-graph/navigation line because it tackles both ends of the problem: richer perception and cheaper prompting. A better map is not useful if the LLM drowns in it.

The 3D octant interface is a practical idea. It turns a global graph into first-person spatial language without forgetting the rooms behind and beside the robot. That makes it a natural neighbor to SG-Nav, HOV-SG, MSGNav, and SayPlan.

## Related

- [[sg-nav-online-3d-scene-graph]]: SG-Nav uses an online 3D scene graph for zero-shot ObjectNav. OmniVLN extends the scene-graph idea with omnidirectional sensing, persistent-homology room partitioning, and 3D octant prompting.
- [[hierarchical-open-vocabulary-3d-scene-graphs]]: Both use hierarchical 3D scene structure. OmniVLN focuses more on live omnidirectional perception and token-efficient LLM prompting for cross-platform robots.
- [[msgnav-3d-scene-graphs]]: MSGNav preserves multimodal evidence on graph edges. OmniVLN instead emphasizes five-layer DSG hierarchy, room topology, and multi-resolution prompt compression.
- [[sayplan-grounding-large-language-models-using]]: Both use hierarchical 3D scene graphs to reduce LLM planning complexity. SayPlan assumes a 3DSG for task planning; OmniVLN builds an online DSG from omnidirectional perception for navigation.
- [[omnidirectional-dsg-reasoning]]: Concept page for the paper's core abstraction.
