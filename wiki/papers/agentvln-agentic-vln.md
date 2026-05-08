---
slug: agentvln-agentic-vln
title: "AgentVLN: Towards Agentic Vision-and-Language Navigation"
arxiv_id: 2603.17670
s2_id: "73a08f336df18de99df559afa0cd9feaef908a38"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 1
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [VLN, VLM-agent, edge-deployment, skill-library, spatial-reasoning]
key_concepts: [vlm-as-brain, cross-space-representation-mapping, query-driven-perceptual-chain-of-thought]
related_papers: [embodied-navigation-foundation-model, navgpt-explicit-reasoning-vision-language-navigation, think-global-act-local-dual-scale]
cited_by: []
---

# AgentVLN: Towards Agentic Vision-and-Language Navigation

## Problem

AgentVLN targets long-horizon vision-and-language navigation in continuous embodied environments, especially under the constraints of real robot deployment. The paper argues that recent VLM-based VLN systems face three linked problems:

- end-to-end policies trained on video trajectories need large datasets and can implicitly miss 3D geometry,
- dual-system methods can disconnect 3D planners from the VLM's 2D visual representation,
- large 7B-plus VLM navigation agents and auxiliary depth modules create latency and memory costs that make edge deployment difficult.

The core question is whether a smaller VLM can navigate competitively by acting as a high-level controller over explicit perception and planning skills, rather than learning every spatial operation inside the model weights.

## Key idea

AgentVLN uses a [[vlm-as-brain]] architecture. The VLM does not directly emit every low-level action. It interprets the instruction, calls perception skills, selects or refines waypoints, and delegates execution to planning/control skills.

The paper's three main mechanisms are:

1. **Cross-space representation mapping**: project feasible 3D topological waypoints back into the image plane so the VLM can choose among pixel-aligned prompts.
2. **Context-driven fine-grained correction**: when global path prompts are missing or ambiguous, the agent switches to short atomic actions such as Forward, Left, and Right to recover.
3. **QD-PCoT**: Query-Driven Perceptual Chain-of-Thought, where the model asks explicit perceptual questions under spatial ambiguity, receives depth/geometric feedback from tools, and then predicts target pixels more accurately.

This makes the system more agentic than a pure VLN policy: it performs stage routing, tool calls, self-correction, and active perceptual querying.

## Method

### POSMDP formulation

AgentVLN formalizes navigation as a partially observable semi-Markov decision process. The action space is not raw velocity commands or discrete movement tokens; it is a set of skill functions. Perception-level skills have zero-duration effects and return augmented observations, while planning-level skills execute multi-step physical behavior and terminate when their skill-specific condition is met.

### Global path navigation

The perception skill builds or updates an occupancy grid from egocentric RGB-D observations and pose. Feasible 3D path points are generated in the world coordinate system, then projected into the current camera image. This converts implicit 3D topology into explicit visual prompts. The VLM chooses the semantically appropriate prompt in pixel space, and planning skills convert that choice back into a 3D waypoint for robot execution.

When no semantically relevant path projection is visible, AgentVLN does not force a long blind move. It invokes the context-driven fine-grained strategy, outputting local atomic actions conditioned on instruction, history, and current view until a valid global path mapping is recovered.

### Local target localization

When the destination appears to be nearby, AgentVLN switches from global path navigation to local target localization. If the instruction is spatially ambiguous, QD-PCoT makes the VLM generate an intermediate natural-language query such as a depth or distance question. A perception skill answers it, the result is fed back into context, and the VLM predicts target pixel coordinates. Depth and camera geometry then back-project the pixel into a 3D target point.

### Training and implementation

The paper constructs **AgentVLN-Instruct** in Habitat with dynamic stage routing based on target visibility, skill-invocation supervision, localization reasoning, and active question-answer interactions. It also includes LLaVA-Video-178K during training to preserve general multimodal ability.

AgentVLN uses Qwen2.5-VL-3B as the brain. During instruction tuning, the visual encoder and multimodal projector are frozen. The model is trained with AdamW, batch size 128, peak learning rate `2e-5`, cosine annealing, warmup ratio 0.03, 640 x 480 observations, 110 degree field of view, and an 8-frame temporal context window. Experiments use 32 NVIDIA A100 GPUs.

## Results

### R2R-CE and RxR-CE

On R2R-CE Val-Unseen, AgentVLN-3B reports NE 3.88, OS 73.5, SR 67.2, and SPL 64.7. The paper emphasizes that this outperforms larger VLN/VLA baselines. For example:

| Method | Params | R2R-CE SR | R2R-CE SPL |
|---|---:|---:|---:|
| NavFoM | 7B | 56.2 | 51.2 |
| JanusVLN | 8.2B | 60.5 | 56.8 |
| EfficientVLN | 4B | 64.2 | 55.9 |
| DualVLN | 7.1B | 64.3 | 58.5 |
| AgentVLN | 3B | **67.2** | **64.7** |

On RxR-CE Val-Unseen, AgentVLN reaches NE 3.92, SR 69.5, SPL 61.3, and nDTW 74.6, again outperforming EfficientVLN and DualVLN in the table.

### Ablations

The ablation table on R2R shows the contribution of each module:

| Setup | NE down | OS up | SR up | SPL up |
|---|---:|---:|---:|---:|
| Baseline | 6.53 | 48.50 | 38.60 | 35.10 |
| VLM-as-Brain + cross-space mapping | 4.67 | 65.10 | 59.70 | 55.60 |
| + context-driven fine-grained strategy | 3.90 | 72.10 | 65.60 | 63.40 |
| + QD-PCoT | **3.88** | **73.50** | **67.20** | **64.70** |

Temporal context also matters. A 2-frame context reaches 56.7% SR, while the 8-frame context reaches 67.2% SR and 64.7% SPL. Extending the window to 10 frames slightly hurts, which the authors attribute to stale visual features diluting attention.

### Real-world deployment

The paper deploys AgentVLN on a Unitree Go2 quadruped with an Intel RealSense D455 camera and local Jetson edge compute. The skill library includes RTAB-Map for real-time local SLAM and camera utilities for visual prompting and 3D remapping. The paper reports qualitative indoor and outdoor robot navigation, emphasizing that no cloud inference or auxiliary 3D feature fusion module is needed.

## Limitations

AgentVLN still relies on an engineered skill library and external geometry modules. That is a strength for deployment, but it means the "foundation" part of the system is not a single learned policy; robustness depends on SLAM, depth, projection, and controller implementations.

The real-world section is qualitative in the extracted paper text, while the strongest quantitative evidence is in Habitat-based R2R-CE and RxR-CE. The method's real physical reliability would need larger deployment statistics across sites and failure cases.

The paper's comparisons are strong on benchmark metrics, but they are not apples-to-apples with methods that use different observations, panoramic inputs, depth, odometry, or auxiliary modules. The table reports these modalities, but downstream interpretation should keep the sensor stack in view.

## Open questions

- How portable is the skill library across robots with different sensing, locomotion, and SLAM failure modes?
- Can the QD-PCoT query mechanism be learned from real robot interventions rather than generated Habitat supervision?
- Where is the boundary between useful explicit modularity and brittle hand-engineered perception/planning dependencies?

## My take

AgentVLN is a good counterpoint to end-to-end navigation foundation models. It says: do not force a compact VLM to internalize metric geometry; expose geometry as tools, map 3D choices back into the image plane, and let the VLM make semantic decisions where it is strongest.

For the lineage in this wiki, it is less like GNM/ViNT and more like an agentic VLN system: topological/planning structure is externalized as skills, while the VLM performs stage selection and semantic grounding.

## Related

- [[embodied-navigation-foundation-model]]: AgentVLN directly compares against NavFoM in R2R-CE and RxR-CE tables. NavFoM trains a large navigation foundation model over many tasks and embodiments; AgentVLN instead uses a 3B VLM plus explicit perception/planning skills and reports stronger VLN benchmark metrics.
- [[navgpt-explicit-reasoning-vision-language-navigation]]: Both use language-model reasoning for navigation. NavGPT is closer to explicit textual reasoning and planning, while AgentVLN grounds the VLM's decisions through pixel-aligned 3D waypoint prompts, active depth queries, and robot skill calls.
- [[think-global-act-local-dual-scale]]: DUET/HAMT-style VLN methods use graph or trajectory history inside learned VLN models. AgentVLN keeps the global path/navigation structure outside the VLM as callable skills, then maps candidate 3D waypoints into the VLM's 2D visual space.
