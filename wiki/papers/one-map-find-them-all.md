---
slug: one-map-find-them-all
title: "One Map to Find Them All: Real-time Open-Vocabulary Mapping for Zero-shot Multi-Object Navigation"
arxiv_id: 2409.11764
s2_id: "f84f65ebad174a8a7f854cdd351382480cc5f882"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 14
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [objectnav, zero-shot-navigation, open-vocabulary, semantic-map, multi-object-navigation, real-robot]
key_concepts: [open-vocabulary-perception, semantic-belief-map, multi-object-navigation-memory]
related_papers: [visual-language-maps-robot-navigation, vlfm-vision-language-frontier-maps-zero, lm-nav-robotic-navigation-large-pre]
cited_by: []
---

# One Map to Find Them All

## Problem

OneMap studies zero-shot open-vocabulary object navigation, but with a more realistic multi-query setting: the robot must search for a sequence of objects and reuse what it learned from earlier searches.

The paper argues that many zero-shot ObjectNav methods treat each target query as a fresh environment. That wastes semantic information already collected during exploration. Humans do not do this: after searching for a chair, they remember where the kitchen or bedroom was when later asked to find the toilet or bed.

## Key idea

OneMap builds a reusable open-vocabulary semantic belief map online. Instead of storing a query-specific frontier score, it stores CLIP-aligned semantic features and uncertainty per map cell, so later object queries can reuse the same map.

The two important ideas are:

1. **Probabilistic semantic mapping**: fuse patch-level language-aligned features into a persistent 2D map while modeling feature, depth, and projection uncertainty.
2. **Multi-object semantic memory**: reset query-specific search state between goals while keeping the reusable semantic-spatial map intact.

The method is designed for real-time onboard use and is demonstrated on a Boston Dynamics Spot running on a Jetson Orin AGX.

## Method

### Open-vocabulary belief map

From RGB-D images and camera poses, OneMap builds a 2D open-vocabulary belief map `M = (F, sigma^2)`, where each grid cell stores a CLIP-aligned feature vector and a variance. The paper uses SED to extract dense patch-level features in CLIP space, then projects them through depth into 3D and down into the 2D navigation map.

The probabilistic update models three uncertainty sources:

- feature extraction reliability varies with camera distance,
- feature leakage occurs near large depth gradients,
- feature location uncertainty grows with depth noise.

Features are blurred according to location uncertainty using a sparse inverse Gaussian convolution, then fused into the persistent map with a recursive Bayesian/Kalman-style update.

### Object search

For a text query, OneMap embeds the query with CLIP and computes a similarity map over all cells. It tracks four binary submaps:

- observed map,
- semantically explored map,
- searched map for the current query,
- navigable map.

The planner proposes two kinds of navigation goals: semantic frontiers that may reveal more of the target-relevant space, and high-similarity regions already observed but not yet searched for the current query. After each target is found, the query-specific searched map is reset, but the semantic belief map remains.

For target confirmation, OneMap combines the semantic map with an object detector. A detection is accepted only if the corresponding map area is within the top 5% of query similarity scores. This consensus filtering is meant to reduce false positives.

### Benchmark

The paper introduces a multi-object navigation benchmark built on Habitat ObjectNav/HM3D. It contains 236 episodes in 20 scenes over six object categories, with each episode requiring a sequence of three object goals.

## Results

### Single-object HM3D ObjectNav

OneMap outperforms zero-shot baselines ESC and VLFM on both SPL and SR:

| Method | Locomotion training | Semantic training | SPL up | SR up |
|---|---:|---:|---:|---:|
| PIRLNav | yes | yes | 27.1 | 64.1 |
| ZSON | yes | yes | 12.6 | 25.5 |
| ESC | no | no | 22.3 | 39.2 |
| VLFM | yes | no | 30.4 | 52.5 |
| OneMap | no | no | **37.4** | 55.8 |

PIRLNav has higher SR, but it uses task/environment-specific training and human demonstrations. OneMap is zero-shot and has the best SPL in the table.

Consensus filtering matters. Removing it increases false positives from 19.5 to 26.6, drops SPL from 37.4 to 31.2, and drops SR from 55.8 to 48.2.

### Multi-object navigation

On the new multi-object benchmark, OneMap improves over VLFM across all metrics:

| Method | SPL up | SR up | PPL up | PR up |
|---|---:|---:|---:|---:|
| VLFM | 19.90 | 44.92 | 24.87 | 57.34 |
| OneMap | **27.77** | **54.24** | **32.68** | **65.54** |

The paper also shows the efficiency gap grows for later goals. OneMap's SPL improves for the second and third object because the map stores reusable semantic information, while VLFM's query-specific map cannot reuse prior searches in the same way.

### Real robot

The real-world system runs on a Boston Dynamics Spot with a front-facing RealSense D455, a Livox Mid 360 LiDAR, and Fast-LIO2 odometry. The full system runs onboard on a Jetson Orin AGX at about 2 Hz. The authors report real-world multi-object navigation demonstrations and only adapt the feature localization parameter to account for larger depth noise.

## Limitations

The paper notes that the 2D map works well, but a 3D voxel map could be explored. That would increase mapping and planning complexity.

Depth noise remains an important issue because semantic features are projected through depth. The real robot requires adapting the feature localization uncertainty parameter.

The authors also leave outdoor deployment open. Outdoor semantics may be less room-structured, and open-vocabulary object search may not benefit from the same indoor semantic priors.

## Open questions

- How does OneMap scale in memory and latency as the explored environment grows far beyond HM3D-scale scenes?
- Can the probabilistic semantic map be made dynamic when objects move between queries?
- Would a 3D map improve object confirmation enough to justify its extra computational cost?

## My take

OneMap is a nice antidote to query-myopic zero-shot navigation. The central point is practical: if the robot already explored half the home while looking for one object, the next object query should not start semantically blind.

Compared with VLMaps, OneMap is narrower but more deployment-oriented: it focuses on real-time object search, uncertainty-aware feature fusion, and multi-object memory rather than broad language-command execution.

## Related

- [[vlfm-vision-language-frontier-maps-zero]]: VLFM builds a query-conditioned value/frontier map for zero-shot semantic navigation. OneMap differs by building a reusable open-vocabulary feature map that can be queried repeatedly across multiple object goals.
- [[visual-language-maps-robot-navigation]]: Both fuse language-aligned visual features into spatial maps. VLMaps emphasizes natural-language indexing and command execution over 3D/voxel maps; OneMap emphasizes real-time 2D semantic belief mapping, uncertainty-aware fusion, and repeated object search.
- [[lm-nav-robotic-navigation-large-pre]]: OneMap cites LM-Nav as an example of combining language, vision, and navigation models. LM-Nav decomposes instructions into landmark sequences over a pre-explored visual graph; OneMap stores open-vocabulary semantic features in a metric map for online object search.
- [[open-vocabulary-perception]]: OneMap is a concrete mapping variant: patch-level CLIP-aligned features plus uncertainty-aware fusion into a reusable spatial belief map.
