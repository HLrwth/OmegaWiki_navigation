---
title: "Memory Over Maps: 3D Object Localization Without Reconstruction"
slug: "memory-over-maps-3d-object-localization"
arxiv: "2603.20530"
venue: "ICRA"
year: 2026
tags: [object-localization, map-free, visual-memory, VLM, object-goal-navigation, keyframe]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "1472bb787d0e935b1e8fbe199b20b7ff548bcabf"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 0
keywords: [Memory Over Maps, map-free, keyframe memory, VLM re-ranking, object localization, on-demand 3D, ObjectNav]
domain: Robotics
code_url: "https://ruizhou-cn.github.io/memory-over-maps/"
cited_by: []
---

## Problem

3D scene reconstruction pipelines (point clouds, voxel grids, scene graphs) incur substantial mapping time, storage overhead, and scalability limitations. Recent VLMs can perform rich semantic reasoning on 2D observations — is full 3D reconstruction necessary for object localization?

## Key idea

Memory Over Maps: a map-free pipeline that stores only posed RGB-D keyframes as a lightweight visual memory. At query time: (1) retrieve candidate keyframes using image-text similarity; (2) re-rank with a VLM; (3) construct a sparse on-demand 3D estimate via depth backprojection and multi-view fusion. No global 3D representation constructed upfront.

## Method

Scene indexing: store N posed RGB-D keyframes + text embeddings per frame. Query: CLIP retrieval → VLM re-ranking → sparse depth backprojection + multi-view fusion for 3D target estimate. Downstream: use the 3D target estimate for object-goal navigation. No task-specific training.

## Results

Scene indexing >100× faster than reconstruction-based methods with substantially less storage. Strong performance on multiple ObjectNav benchmarks without task-specific training. Demonstrates that 2D visual memory with on-demand 3D can replace dense 3D reconstruction for object-centric navigation.

## Limitations

Keyframe storage grows linearly with exploration. Re-ranking with VLM adds query-time latency. Sparse on-demand 3D may be insufficient for precise manipulation tasks.

## Open questions

- How does performance scale with keyframe density vs. reconstruction quality?
- Can on-demand 3D estimates support manipulation in addition to navigation?

## My take

An important rethinking of when 3D reconstruction is truly necessary. The map-free design offers massive preprocessing savings with competitive accuracy. The >100x speedup finding is striking and practically impactful.

## Related

- [[scene-graph]]
- [[topological-map]]
- [[open-vocabulary-perception]]

## Claims

- supports: [[map-free-keyframe-memory-replaces-reconstruction-for-objectnav]]
