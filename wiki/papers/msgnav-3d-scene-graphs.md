---
slug: msgnav-3d-scene-graphs
title: "MSGNav: Unleashing the Power of Multi-modal 3D Scene Graph for Zero-Shot Embodied Navigation"
arxiv_id: 2511.10376
s2_id: "8bcf342c5ddaa7c1a7717d1bb01320676f089610"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 3
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [zero-shot-navigation, scene-graph, open-vocabulary, objectnav, multimodal-goals]
key_concepts: [scene-graph, open-vocabulary-perception, visibility-based-viewpoint-decision]
related_papers: [sg-nav-online-3d-scene-graph, conceptgraphs-open-vocabulary-3d-scene-graphs, unigoal-towards-universal-zero-shot-goal]
cited_by: []
---

# MSGNav: Multi-modal 3D Scene Graphs for Zero-Shot Navigation

## Problem

MSGNav studies zero-shot goal-oriented embodied navigation with open-vocabulary goals. The target may be an object category, an image, or a language description. The agent must navigate without task-specific training or fine-tuning.

The paper focuses on two weaknesses in existing zero-shot scene-graph navigation. First, traditional 3D scene graphs often compress visual context into text-only relation edges, which loses evidence needed for open-vocabulary and ambiguous goals. Second, after a target location is found, the agent can still fail the "last mile" by stopping at a nearby but poor viewpoint where the target is not actually visible.

## Key idea

MSGNav introduces a **Multi-modal 3D Scene Graph (M3DSG)** and a navigation pipeline around it. The M3DSG keeps object nodes but replaces text-only relation edges with preserved RGB-D image evidence for co-occurring object pairs. This lets the VLM inspect visual relationships later instead of trusting a fixed relation label extracted earlier.

The full system has four main pieces:

1. **Key Subgraph Selection (KSS)**: compress, focus, and prune the graph so VLM reasoning only sees a small target-relevant subgraph.
2. **Adaptive Vocabulary Update (AVU)**: add new object words proposed by the VLM during exploration instead of staying limited to ScanNet/HM3D-style vocabularies.
3. **Closed-Loop Reasoning (CLR)**: store past VLM decisions as decision memory and use them to guide later reasoning.
4. **Visibility-based Viewpoint Decision (VVD)**: choose a final navigation viewpoint based on visibility to the target point cloud, not just nearest traversable position.

## Method

### M3DSG construction

At each time step, MSGNav incrementally updates a scene graph `S = (O, E)` from RGB-D observations and pose. Object nodes store ID, category, 3D position, bounding box, semantic mask, point cloud, visual feature, and room location. The paper uses YOLO-World for open-vocabulary detection, SAM for masks, and CLIP for visual embeddings.

Edges are the unusual part. For nearby object pairs, an edge stores a set of RGB-D frames where the pair co-occurs. This "image edge" preserves relation evidence without repeatedly querying a VLM for textual relation labels. The authors argue this improves construction efficiency, enables visual replenishment when perception is uncertain, and supports unconstrained vocabulary updates.

### Key subgraphs and vocabulary

Because the graph grows over exploration, MSGNav converts it into a compact prompt with a Compress-Focus-Prune procedure:

- compress the graph into an adjacency-list representation with essential node attributes,
- ask the VLM to focus on the top-k objects related to the target,
- greedily select image edges that cover the most relevant object relationships.

The paper reports that this reduces token cost by over 95% and uses about 4 images per VLM query on average.

Adaptive Vocabulary Update starts from ScanNet-200 vocabulary and lets the VLM propose novel vocabulary from preserved visual evidence. The new terms are added back into the vocabulary used during later exploration.

### Closed-loop reasoning and last mile

Closed-Loop Reasoning stores previous exploration responses in a decision memory, then includes this memory in future VLM queries. This is distinct from scene memory: it remembers what the agent decided and why, not only what objects were seen.

VVD samples candidate viewpoints around the localized target, filters them for traversability, and scores each by how much of the target point cloud is visible without occlusion. The highest-visibility candidate becomes the navigation point.

## Results

### GOAT-Bench Val Unseen

MSGNav is evaluated on GOAT-Bench, a multimodal lifelong open-vocabulary navigation benchmark with 360 episodes, 36 scenes, 2,669 subtasks, and 36 novel goal categories. It is training-free and uses GPT-4o as the main VLM.

| Method | Training-free | SR up | SPL up |
|---|---:|---:|---:|
| Modular CLIP on Wheels | yes | 16.1 | 10.4 |
| Modular GOAT | yes | 24.9 | 17.2 |
| 3D-Mem | yes | 28.8 | 15.8 |
| TANGO | yes | 32.1 | 16.5 |
| MTU3D | no | 47.2 | 27.7 |
| MSGNav | yes | **52.0** | **29.6** |

The paper emphasizes that MSGNav exceeds both training-free systems and the training-based MTU3D baseline on this split.

### HM3D-ObjNav

On HM3D-ObjNav, MSGNav reports 74.1% SR and 33.4% SPL. This is slightly ahead of WMNav on SR and approximately tied on SPL:

| Method | Training-free | SR up | SPL up |
|---|---:|---:|---:|
| SG-Nav | yes | 49.6 | 25.5 |
| InstructNav | yes | 58.0 | 20.9 |
| VLFM | no | 62.6 | 31.0 |
| DORAEMON | yes | 66.5 | 20.6 |
| WMNav | yes | 72.2 | 33.3 |
| MSGNav | yes | **74.1** | **33.4** |

### Ablations

On the first episode of each GOAT-Bench validation-unseen scene, the baseline 3D-Mem setup reaches 28.8% SR and 20.2% SPL. Adding M3DSG raises this to 43.8% SR and 28.0% SPL. Adding VVD raises it to 56.3% SR and 34.7% SPL. The full system with M3DSG, VVD, AVU, and CLR reaches 60.0% SR and 37.0% SPL.

The scene-graph ablation shows why image edges matter: node-only graph gives 51.8% SR and 31.2% SPL, traditional ConceptGraphs-style text relation graph gives 56.2% SR and 32.7% SPL, and M3DSG gives 60.0% SR and 37.0% SPL.

VVD mitigates the last-mile problem. At the standard GOAT success threshold of 0.25 m, SR improves from 33.91% without VVD to 51.97% with VVD. As the success threshold relaxes, both versions improve, showing that many failures are near-target viewpoint failures rather than complete target-localization failures.

## Limitations

The paper explicitly notes that scene graph methods still suffer from low inference efficiency due to VFM and VLM latency. M3DSG reduces prompt cost, but real-time deployment still depends on faster graph construction and faster model inference.

VVD mitigates the last-mile problem but does not fully solve it. Even with visibility scoring, some near-target failures remain, and the authors suggest active perception or reinforcement learning as future directions.

The method assumes RGB-D observations and point clouds precise enough to support object nodes, edge images, and target visibility scoring. Monocular or noisy-depth deployment would be harder.

## Open questions

- Can image-edge M3DSG be built at robot control rates in real homes, not just benchmark simulators?
- How should old edge images be pruned when graph size grows over long deployments?
- Can the last-mile viewpoint policy be learned from active perception data rather than hand-scored visibility?

## My take

MSGNav is a strong addition to the scene-graph navigation branch because it identifies a real weakness in text-only graph edges: they throw away visual evidence too early. The image-edge idea is simple and useful. It also fits the wiki's current topological/scene-graph hybrid thread: structure is not enough unless the agent can keep revisiting the visual evidence behind the structure.

The last-mile framing is also important. Many zero-shot navigation papers report target localization, but a robot can still fail if it stops at the wrong viewpoint. MSGNav makes that failure mode explicit and measurable.

## Related

- [[sg-nav-online-3d-scene-graph]]: SG-Nav uses online 3D scene graph prompting for zero-shot ObjectNav. MSGNav extends this direction by preserving image evidence on edges, adding adaptive vocabulary updates, and explicitly solving final viewpoint selection with VVD.
- [[conceptgraphs-open-vocabulary-3d-scene-graphs]]: MSGNav compares against ConceptGraphs-style text relation graphs in ablation. The difference is that ConceptGraphs stores explicit relation labels, while M3DSG stores image edges so the VLM can inspect visual evidence later.
- [[unigoal-towards-universal-zero-shot-goal]]: Both address multi-modal/universal goal-oriented navigation. UniGoal generalizes SG-Nav's scene-graph prompting to universal goals, while MSGNav focuses on multimodal graph construction, vocabulary update, closed-loop reasoning, and last-mile viewpoint choice.
- [[scene-graph]]: MSGNav adds the M3DSG variant: object nodes plus visual image edges rather than only textual relation edges.
