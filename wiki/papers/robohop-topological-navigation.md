---
slug: robohop-topological-navigation
title: RoboHop: Topological Navigation
arxiv_id: 2405.05792
s2_id: 
year: 2024
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [topological-map, open-vocabulary, segment-map, objectnav, zero-shot]
key_concepts:
  - segment-level-topological-map
  - topological-map
  - open-vocabulary-perception
related_papers:
  - semi-parametric-topological-memory-navigation
  - lm-nav-robotic-navigation-large-pre
  - vint-foundation-model-visual-navigation
  - conceptgraphs-open-vocabulary-3d-scene-graphs
  - vlmaps-visual-language-maps-robot
cited_by: []
---

# RoboHop: Topological Navigation

## Problem

RoboHop addresses a gap between image-level topological navigation and semantically rich 3D maps. Classic topological maps use images as nodes and edges as reachability, which is compact and useful for navigation but weak at object-level reasoning. 3D scene graphs and metric semantic maps can represent objects, but they require more geometry, pose, and reconstruction machinery.

The paper asks whether a robot can build a purely topological map whose nodes are not whole images, but semantically meaningful image segments. This would preserve topological simplicity while making the map open-vocabulary queryable.

## Key idea

RoboHop represents the environment as a graph of image segments:

- Nodes are SAM segments with pixel centroid, mask, and visual descriptor.
- Inter-image edges associate matching segments across nearby frames, creating persistent segment tracks.
- Intra-image edges connect neighboring segments inside a frame using Delaunay triangulation or a complete within-image graph.

Navigation becomes "hopping" over segment nodes. A plan is a shortest path through persistent segment tracks, and the robot can servo toward the currently tracked segment before hopping to the next one. The map remains topological: it does not require 3D reconstruction, image poses, or a learned navigation policy.

## Method

RoboHop starts from a sequence of images. For each image, it uses SAM to extract class-agnostic segments, filters common "stuff" such as floor/wall/ceiling with CLIP, and computes descriptors for remaining segments using DINO or DINOv2. Each segment becomes a graph node with centroid, mask, and descriptor.

Edges have two types:

- **Intra-image edges:** connect neighboring segments in the same image, usually via Delaunay triangulation over pixel centroids. The paper also studies an Intra-All variant that fully connects segments within an image.
- **Inter-image edges:** connect a segment in one image to its best descriptor match in a nearby future image, if similarity exceeds a threshold. If no segment matches, RoboHop keeps one best edge to preserve graph connectivity.

Node descriptors are improved with graph-convolution-style neighborhood aggregation. This adds local "place" context to each segment descriptor and reduces perceptual aliasing during segment-level localization.

For planning, RoboHop runs Dijkstra between source and destination segment nodes. It sets inter-image edge weight to 0 and intra-image edge weight to 1, encouraging paths that follow persistent segment tracks across frames and only hop within an image when needed. For relational text queries, GPT-4 parses a query into target and reference descriptions, CLIP retrieves candidate segment nodes for each, and Dijkstra selects the object goal based on shortest graph distance between candidate target/reference nodes.

The paper proposes both discrete and continuous control. Discrete control tracks the current segment by horizontal image offset, switches to the next segment when the area ratio indicates the subgoal is reached, and explores if localization is lost. Continuous control uses all matched query segments in a local submap, weighting horizontal offsets by graph distance to the goal.

## Results

The experiments are preliminary but cover the core pieces of the representation.

For segment association in GibsonEnv, using 544 SAM segment views of 68 objects from 18 categories:

| Descriptor | Object instance recognition | Object category recognition |
|------------|-----------------------------|-----------------------------|
| CLIP | 35.11% | 62.87% |
| DINO | 56.43% | 79.04% |

DINO is better for instance and category matching in this setting, while CLIP remains useful for open-vocabulary language queries.

For segment-level localization on the GPCampus visual place recognition dataset, the paper reports that graph convolution layers and inter-image edges improve Recall@1 localization for both DINO and DINOv2 descriptors. Qualitative planning examples on PanoContext-Living and GPCampus show that Intra-DT tends to create smoother object-to-object transitions, while Intra-All allows larger within-image jumps when many segments appear in one frame.

The navigation trials are zero-shot and preliminary. In Habitat and real-world supplementary trials, a robot uses segment-level plans and simple visual servoing to move toward object goals without training a task-specific policy.

## Limitations

The paper lists several concrete limitations:

- Segment association is the bottleneck; repetitive structures can cause mismatches.
- Dynamic environment changes are not handled.
- SAM+CLIP "stuff" filtering is imperfect, so ground/wall segments can persist and distort plans.
- Repeatable segmentation across revisits is difficult, and wrong segment area ratios can break hop-state decisions.
- Relational queries through an LLM can fail when metric information is needed, such as deciding whether two objects are truly next to each other.

The method is also much more a mapping/planning representation than a complete robust navigation stack; the real-world navigation evidence is preliminary.

## My take

RoboHop is a beautiful bridge between SPTM-style topological maps and open-vocabulary scene representations. It keeps the "graph over what I can see" spirit of topological navigation, but lowers the node granularity from image to segment.

The important conceptual move is segment tracks: persistent visual entities become the navigation substrate, not just semantic labels attached to image nodes. That makes RoboHop especially relevant to the wiki's scene-graph/topological-memory hybrid thread.

## Related

- [[semi-parametric-topological-memory-navigation]] uses images as topological nodes with learned reachability; RoboHop replaces image nodes with segment nodes and segment tracks.
- [[lm-nav-robotic-navigation-large-pre]] adds CLIP/LLM language grounding over a topological map; RoboHop makes the map itself open-vocabulary at segment level.
- [[conceptgraphs-open-vocabulary-3d-scene-graphs]] and [[vlmaps-visual-language-maps-robot]] build richer 3D semantic maps; RoboHop intentionally stays purely topological and image-based.
- [[vint-foundation-model-visual-navigation]] learns a general visual navigation policy; RoboHop avoids policy learning and instead uses graph search plus visual servoing over segment plans.
