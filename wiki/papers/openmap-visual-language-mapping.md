---
slug: openmap-visual-language-mapping
title: "OpenMap: Instruction Grounding via Open-Vocabulary Visual-Language Mapping"
arxiv_id: 2508.01723
s2_id: "219d272dedbe1f25366bf27ac0f77aee3d2d0f68"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 1
year: 2025
venue: ACM MM
importance: 1
status: landmark
maturity: 3
tags: [open-vocabulary, visual-language-mapping, instruction-grounding, 3d-semantic-mapping, embodied-navigation]
key_concepts: [open-vocabulary-perception, instruction-to-instance-grounding]
related_papers: [visual-language-maps-robot-navigation, conceptgraphs-open-vocabulary-3d-scene-graphs, hierarchical-open-vocabulary-3d-scene-graphs]
cited_by: []
---

# OpenMap: Instruction Grounding via Open-Vocabulary Visual-Language Mapping

## Problem

OpenMap studies how to ground free-form navigation instructions to specific 3D scene instances in an open-vocabulary map. The paper argues that existing visual-language maps have two linked weaknesses:

1. multi-view instance aggregation is often structurally driven, so nearby or overlapping objects can be merged incorrectly, and
2. instruction grounding often restricts LLM outputs to predefined labels or scene lexicons, which weakens fine-grained references such as "the chair near the dining table" or demand-driven commands like "I am hungry."

The paper is about map construction and instruction-to-target retrieval, not a complete closed-loop navigation policy.

## Key idea

OpenMap combines two pieces:

- **Structural-Semantic Consensus Mapping**: merge 2D masks into 3D instances only when both geometric containment/observability and vision-language feature similarity agree.
- **Instruction-to-Instance Grounding**: use an LLM to turn a generic navigation instruction into a precise instance description, query the open-vocabulary map, then use local spatial context to select the intended instance.

This makes OpenMap an instance-level open-vocabulary map designed for instructions richer than simple category lookup.

## Method

### Structural-semantic consensus

For each RGB-D frame, OpenMap generates 2D object masks and extracts open-vocabulary visual-language features. Masks are back-projected to 3D point clouds.

For two masks `m_i` and `m_j`, OpenMap computes:

- structural consensus: whether other views observe one mask containing both candidate masks,
- semantic similarity: cosine similarity between their vision-language features.

The paper defines structural consensus as:

```
R_struc(m_i, m_j) = |S(m_i, m_j)| / |O(m_i, m_j)|
```

and semantic similarity as:

```
R_seman(m_i, m_j) = cos(f_i, f_j)
```

Masks are merged when the product of structural and semantic agreement exceeds a threshold:

```
R_struc(m_i, m_j) * R_seman(m_i, m_j) >= tau_thres
```

The implementation uses an iterative merging procedure, gradually relaxing an observer-count threshold. After merging, OpenMap selects masks that best cover each 3D instance and aggregates CLIP features from multi-level crops to form the instance embedding. The paper uses CropFormer for 2D segmentation, OVSAM for efficient region features during semantic-consensus computation, and CLIP ViT-H for final feature aggregation.

### Instruction grounding

OpenMap uses two LLM dialogue rounds.

First, the LLM converts a generic navigation instruction into a precise target instance description. Unlike VLMaps-style parsing into fixed labels, this step is not constrained to a predefined scene dictionary.

Second, OpenMap retrieves the top candidate instances by text-image similarity, then supplies the LLM with candidate location, semantic similarity, and nearby objects. Nearby context is gathered with a KD-tree search for the nearest instances within a 2-meter radius. The LLM then selects the final target instance from the candidate set.

The paper uses `N_c = 8` candidate instances and `N_s = 5` nearby instances in the reported implementation.

## Results

### ScanNet200 mapping

On ScanNet200, OpenMap is evaluated as a fully zero-shot mask and semantic mapping method. It outperforms the two fully zero-shot baselines in the paper:

| Method | Semantic AP | AP50 | AP25 | Class-agnostic AP |
|---|---:|---:|---:|---:|
| OVIR-3D | 9.3 | 18.7 | 25.0 | 14.4 |
| MaskClustering | 12.0 | 23.3 | 30.1 | 19.0 |
| OpenMap | **14.3** | **26.0** | **33.3** | **19.8** |

OpenMap remains below supervised Mask3D in class-agnostic mask quality, but it is competitive with open-vocabulary methods that use supervised mask proposals.

### Matterport3D target retrieval

For navigation target retrieval on Matterport3D, OpenMap compares against NLMap, VLMap, and ConceptGraphs. Success means the retrieved target is within 1 meter of the ground-truth target center.

| Method | SR | SR4 | SR8 | SR16 |
|---|---:|---:|---:|---:|
| NLMap | 25.1 | 28.4 | 31.5 | 37.1 |
| VLMap | 27.2 | 29.7 | 32.1 | 37.5 |
| ConceptGraphs | 40.9 | 43.4 | 50.6 | 54.9 |
| OpenMap | **49.6** | **58.3** | **68.2** | **73.7** |

The paper reports gains across object-goal, demand-driven, and language-guided instruction types.

### Ablations

The mapping ablation supports the paper's main claim: structural and semantic agreement are complementary. Structural-only mapping reaches 12.2 AP, semantic-only reaches 10.1 AP, and both together reach 14.3 AP.

The grounding ablation shows that both LLM instruction parsing and OpenMap-assisted candidate selection matter. Removing both gives 38.1 SR; instruction parsing alone gives 47.2 SR; instance selection alone gives 44.7 SR; both together give 49.6 SR.

## Limitations

OpenMap evaluates target retrieval after full-scene mapping. It does not demonstrate a closed-loop robot that incrementally maps, replans, and navigates under time pressure.

The system still depends on high-quality RGB-D reconstruction, 2D segmentation, CLIP-like feature quality, and LLM reasoning. It also uses fixed labels for nearby objects when presenting candidate context to the LLM, even though the primary target query remains open-vocabulary.

The paper's own comparison shows that fully zero-shot mask quality remains well below supervised Mask3D, so downstream grounding can still inherit segmentation and reconstruction errors.

## Open questions

- Can the structural-semantic consensus update online at robot navigation speed?
- How robust is instruction-to-instance grounding when the scene is only partially observed?
- Can the LLM candidate-selection step be made local and deterministic enough for onboard robot use?

## My take

OpenMap is a strong bridge between VLMaps-style dense feature maps and ConceptGraphs-style object-centric maps. Its main contribution is not just "add CLIP to a map"; it is the instance association criterion. The structural-semantic product is a clean way to avoid merging adjacent objects that are geometrically close but semantically distinct.

The instruction-grounding module is also important for this wiki's navigation thread. It turns map lookup from category retrieval into contextual target selection: not just "chair", but "the chair implied by wanting to eat."

## Related

- [[visual-language-maps-robot-navigation]]: VLMaps stores open-vocabulary language features in a spatial map and grounds language by feature similarity. OpenMap adds instance-level aggregation and richer instruction-to-instance grounding.
- [[conceptgraphs-open-vocabulary-3d-scene-graphs]]: ConceptGraphs builds object-centric open-vocabulary scene graphs for planning. OpenMap focuses more narrowly on robust instance-level map construction and target retrieval from free-form instructions.
- [[hierarchical-open-vocabulary-3d-scene-graphs]]: HOV-SG organizes open-vocabulary perception into floor-room-object hierarchies for navigation. OpenMap instead improves object-instance aggregation and local contextual target selection.
- [[open-vocabulary-perception]]: OpenMap is a concrete example of fusing open-vocabulary 2D features into 3D instance memory for navigation grounding.
