---
slug: div-nav-spatial-relationships
title: "DIV-Nav: Open-Vocabulary Spatial Relationships for Multi-Object Navigation"
arxiv_id: 2510.16518
s2_id: "677ec304233342932a77b16121e64e165f2d1b9b"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 0
year: 2025
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [objectnav, zero-shot-navigation, spatial-relationships, open-vocabulary, multi-object-navigation]
key_concepts: [open-vocabulary-perception, spatial-relation-navigation, semantic-belief-map]
related_papers: [one-map-find-them-all, vlfm-vision-language-frontier-maps-zero, visual-language-maps-robot-navigation]
cited_by: []
---

# DIV-Nav: Spatial Relationships for Multi-Object Navigation

## Problem

DIV-Nav studies zero-shot multi-object navigation with spatial relationship queries such as "find the remote on the table" or "find the blue rug inside the bathroom." Existing open-vocabulary ObjectNav systems usually handle simple object labels or sequential single-object goals, but not online spatial constraints between objects.

The paper's key constraint is real-time online mapping. It avoids requiring a complete offline 3D reconstruction before query answering.

## Key idea

DIV-Nav extends OneMap-style semantic belief mapping with a Decompose-Intersect-Validate loop:

1. **Decompose** the natural-language query into simpler object/location queries using an LVLM.
2. **Intersect** per-target semantic similarity maps with continuous-valued scoring to find places where all required objects likely co-exist.
3. **Validate** candidate regions in image space with the LVLM against the original spatial constraint.

The intersection map guides frontier exploration toward spatially relevant regions, rather than merely searching for the primary object and checking the relation afterward.

## Method

### Query decomposition

DIV-Nav uses Phi-4-multimodal-instruct as the onboard LVLM. It extracts explicitly mentioned targets, inferred high-level concepts/locations, implicit objects from demands, the primary target, and spatial relationships to that primary target. It keeps proximity-style relations such as "in", "on top", and "near", while discarding non-proximity relations such as "not in" or "far from".

### Semantic map intersection

The system inherits OneMap's uncertainty-aware semantic belief map: patch-level CLIP-aligned image features are projected into a 2D map with depth and pose, and the map can be queried with text embeddings to produce similarity maps.

For a decomposed target set `Q`, DIV-Nav computes one similarity map per query and combines them with a continuous-valued intersection:

```
S_int(x, y) = min_i S_i(x, y)
```

This highlights cells where all queried objects are likely to be present. To avoid losing guidance early in exploration, before all objects have been observed, the final score blends the intersection with the strongest individual match:

```
S_comb(x, y) = alpha * S_int(x, y) + (1 - alpha) * max_i S_i(x, y)
```

with `alpha = 0.9`.

### Navigation and validation

Navigation candidates come from semantic frontiers and high-scoring clusters. A* plans over the navigable map. Candidate detections must pass consensus filtering: the detector must fire and the cell must be in the top 5% of `S_comb`. Then the robot approaches within 0.5 m and asks the LVLM to validate both target presence and the original spatial relation. If validation fails, search continues.

## Results

### MultiON/HSSD simulation

On the MultiON challenge minival split, DIV-Nav improves over RL-based challenge baselines and OneMap given the decomposed primary target:

| Method | SRAT up | Progress up | SR up | FP down | TNF down |
|---|---:|---:|---:|---:|---:|
| MOPA | 0.05 | 0.02 | 0.00 | - | - |
| IntelliGO Labs | 0.23 | 0.10 | 0.03 | - | - |
| OneMap | 0.24 | 0.10 | 0.03 | 0.76 | 0.00 |
| DIV-Nav | **0.30** | **0.14** | **0.04** | **0.44** | 0.25 |

Absolute success remains low. The paper attributes this to low 256 x 256 observations, reduced LVLM effectiveness on simple benchmark graphics, fine-grained object descriptions that challenge CLIP, and small/occluded objects.

### Real robot

DIV-Nav is deployed on a Boston Dynamics Spot with a front-facing RealSense D455, Livox Mid 360 LiDAR, Fast-LIO2 odometry, and onboard Jetson Orin AGX. Except for GPT-4o-mini, the stack runs onboard. The map update rate is 1.6 Hz; LVLM decomposition averages 1.046 s and validation averages 1.757 s per candidate.

Across 15 real-world multi-object episodes in four environments, DIV-Nav finds 40 of 45 targets, or 88% success per object. OneMap finds 24 of 45, or 53%. DIV-Nav has 0% false positives versus OneMap's 40%, but a higher terminate-not-found rate, 11.11%, because LVLM validation sometimes rejects correct detections or the requested spatial relation is actually unsatisfied.

## Limitations

The paper lists three main limitations. First, semantic mapping struggles with small or occluded objects due to CLIP feature-space limits and map resolution. Second, LVLM validation can fail even when the semantic map correctly localizes a target. Third, DIV-Nav currently handles proximity-style relationships, not "far from", "between", or directional relations.

Dynamic obstacles are outside the semantic reasoning contribution; the authors list more advanced local planning for dynamics as future work.

## Open questions

- How should the system represent and reason about unsatisfiable spatial constraints?
- Can the intersection idea be extended to directional and non-proximity relations without needing full 3D scene graphs?
- Would a stronger local LVLM reduce false rejections enough for fully onboard deployment?

## My take

DIV-Nav is a direct and useful follow-up to OneMap. OneMap says "reuse semantic memory across object goals"; DIV-Nav says "now make the query relational." The continuous intersection trick is lightweight and practical, and the validation stage catches the obvious failure where the right object type is found in the wrong relation.

The low simulation numbers are not a dealbreaker here. The real-world results are the more relevant signal because the method is designed around online robot sensing, open-vocabulary maps, and LVLM validation.

## Related

- [[one-map-find-them-all]]: DIV-Nav directly builds on OneMap's semantic belief map and navigation framework, adding LVLM query decomposition, similarity-map intersection, and spatial-relation validation.
- [[vlfm-vision-language-frontier-maps-zero]]: VLFM scores frontiers for simple object goals. DIV-Nav extends the zero-shot frontier/map family to relational multi-object queries.
- [[visual-language-maps-robot-navigation]]: VLMaps supports descriptive spatial language over pre-built maps; DIV-Nav performs online search with spatial relation constraints and no complete pre-built reconstruction.
- [[open-vocabulary-perception]]: DIV-Nav exposes a limitation of CLIP-style open-vocabulary maps: they support simple object queries well, but spatial relationships need decomposition, map-level composition, and LVLM validation.
