---
slug: deployable-embodied-vln-system
title: "HiCo-Nav: A Deployable Embodied Vision-Language Navigation System with Hierarchical Cognition and Context-Aware Exploration"
arxiv_id: 2604.21363
s2_id:
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [vln, deployable-robotics, cognitive-memory-graph, frontier-exploration, open-vocabulary, real-world-robot]
key_concepts: [cognitive-memory-graph, open-vocabulary-perception, long-horizon-vln]
related_papers: [vlfm-vision-language-frontier-maps-zero, sg-nav-online-3d-scene-graph, unigoal-towards-universal-zero-shot-goal, film-nav-efficient-vlm-adaptation]
cited_by: []
---

# A Deployable Embodied VLN System

## Problem

HiCo-Nav addresses the systems gap between strong VLM reasoning and real-time embedded robot navigation. The paper argues that deployable VLN has to satisfy two conflicting requirements:

- high-frequency perception, obstacle avoidance, and local control;
- slower but richer semantic memory and VLM/LLM reasoning.

Existing lightweight systems can run in real time but reason shallowly; VLM-heavy systems reason better but often block the control loop with expensive inference.

## Key idea

HiCo-Nav uses a hierarchical asynchronous architecture:

1. a real-time perception/action layer,
2. an online cognitive memory graph,
3. an asynchronous VLM reasoning layer.

The system also replaces greedy frontier selection with a context-aware global exploration policy formulated as a Weighted Traveling Repairman Problem (WTRP), minimizing expected time-to-discovery rather than only chasing the locally highest semantic score.

## Method

### Cognitive memory graph

HiCo-Nav constructs a bipartite Cognitive Memory Graph (CMG):

```
G = (V_a, V_o, E)
```

where visual anchors are selected keyframes, object nodes are detected 3D objects, and edges indicate which anchors observe which objects. The robot uses Livox LiDAR, a RealSense camera, LiDAR SLAM, YOLO-World, Mobile-SAM, depth, and CLIP features.

Object nodes are merged using a joint geometric/semantic score combining 3D IoU and CLIP similarity. To keep memory compact, visual-anchor selection is formulated as a weighted set multicover problem solved with ILP, ensuring each object remains covered by enough anchors while reducing redundant memory.

### Asynchronous VLM reasoning

The system decomposes the CMG into subgraphs. A VLM first extracts target objects and related contextual objects from the instruction, then prioritizes target/related subgraphs. Remaining subgraphs are ranked with CLIP similarity. A separate reasoning thread queries Qwen3-Omni over subgraphs to decide whether the target is visible, choose the best visual anchor, localize the target with a box, and provide concise evidence.

This lets high-level reasoning continue in parallel with real-time navigation.

### Context-aware exploration and WTRP

For unseen targets, HiCo-Nav scores frontiers using:

- **structural-semantic propagation** from objects already in the CMG,
- **task-aware semantic modulation** from VLM-extracted related objects,
- **out-of-boundary visual evidence** from anchor images that see beyond the explored map boundary.

Frontier utilities are converted into priority weights, and goal ordering is solved as a WTRP. Transition costs account for travel distance, heading change, motion consistency, and local frontier structure. A* and a local planner execute the selected mid-term goal.

## Results

### Simulation

HiCo-Nav is evaluated on HM3D, MP3D, HM3D-OVON, and TextNav.

ObjectNav:

| Dataset | SR | SPL |
|---|---:|---:|
| MP3D | 48.5 | 21.5 |
| HM3D | 61.0 | 31.8 |

On MP3D it outperforms WMNav's 45.4 SR / 17.2 SPL. On HM3D it has the highest SR in the table, slightly below ApexNav on SPL.

Open-vocabulary HM3D-OVON val unseen:

| Method | SR | SPL |
|---|---:|---:|
| TANGO | 35.5 | 19.5 |
| MTU3D | 40.8 | 12.1 |
| HiCo-Nav | **52.4** | **20.7** |

TextNav:

| Method | SR | SPL |
|---|---:|---:|
| UniGoal | 20.2 | 11.4 |
| HiCo-Nav | **27.8** | **12.9** |

### Efficiency

On the first 100 HM3D episodes, HiCo-Nav's online variant completes tasks in 21.5 s on average, faster than VLFM's 33.9 s, ApexNav's 44.4 s, SG-Nav's 569.3 s, and UniGoal's 298.3 s. Per-frame time is 0.22 s online, with high reasoning capability due to asynchronous VLM processing.

### Real robot

The system is deployed on a Unitree quadruped with Mid-360 LiDAR, RealSense D455, and Jetson Orin NX, using online Qwen3-Omni reasoning. It processes perception at 10 FPS and selects visual anchors every 1-2 seconds. Across voice-command object search tasks, success is 95% for large objects and 65% for small objects. The paper attributes the small-object gap mainly to robot vibration causing image blur and weaker detection.

### Ablation

On TextNav, removing WTRP causes the largest drop: SR falls from 27.8 to 25.4 and SPL from 12.9 to 11.8. Removing out-of-boundary visual evidence and structural-semantic score also reduces performance.

## Limitations

The failure analysis shows that 2D mapping cannot handle cross-floor navigation: different-floor failures account for 13.9% of MP3D and 18.5% of HM3D outcomes. False positives are also substantial, especially on MP3D, partly due to dataset annotation errors and perceptual confusion under difficult viewpoints.

The real-world evaluation is promising but small: 40 voice-command object searches split into large and small objects. High-level reasoning uses the online Qwen3-Omni API, so fully offline deployment remains separate from the reported real-robot setup.

## Open questions

- Can the CMG and planner be extended to 3D/multi-floor exploration without losing deployability?
- How does the system behave when the online VLM API is unavailable or delayed?
- Can vibration-robust perception close the small-object real-world gap?

## My take

HiCo-Nav is one of the more systems-minded VLN papers in this wiki. The cognitive memory graph is not just a semantic graph; it is an execution-oriented compromise between raw visual evidence, object abstraction, and VLM query size.

The WTRP formulation is also a nice move. It directly attacks the oscillation problem in greedy frontier systems by optimizing the order in which promising regions should be visited.

## Related

- [[vlfm-vision-language-frontier-maps-zero]]: VLFM is an efficient zero-shot frontier baseline. HiCo-Nav keeps deployability but adds a cognitive memory graph, asynchronous VLM reasoning, and WTRP-based global exploration.
- [[sg-nav-online-3d-scene-graph]]: SG-Nav uses scene-graph prompting for zero-shot ObjectNav. HiCo-Nav uses a bipartite visual-anchor/object graph and emphasizes asynchronous deployment efficiency.
- [[unigoal-towards-universal-zero-shot-goal]]: UniGoal is a universal zero-shot baseline in the paper. HiCo-Nav outperforms it on TextNav and is much faster in the efficiency study.
- [[film-nav-efficient-vlm-adaptation]]: Both improve frontier/goal selection beyond frozen zero-shot scoring, but FiLM-Nav fine-tunes a VLM policy while HiCo-Nav keeps training-free reasoning and optimizes global frontier order.
