---
slug: world2minecraft-occupancy-driven-scene-construction
title: "World2Minecraft: Occupancy-Driven Simulated Scenes Construction"
arxiv_id: 2604.27578
s2_id: "1e5b7a9a7db73dc8f3f207a3d5c752b71495e6aa"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 1
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [simulation, minecraft, occupancy-prediction, vln, dataset, embodied-ai]
key_concepts: [occupancy-driven-scene-construction]
related_papers: [simworld-robotics, vision-language-navigation-survey-taxonomy]
cited_by: []
---

# World2Minecraft: Occupancy-Driven Scene Construction

## Problem

World2Minecraft asks how to turn real-world indoor scenes into editable, physically interactive simulated environments for embodied AI. The paper argues that common real-to-sim approaches have an awkward tradeoff:

- NeRF/3DGS-like reconstructions can be photorealistic but are not easy to edit or use as physically grounded task environments.
- CAD/layout methods produce cleaner structure but depend on accurate instance segmentation, scale alignment, and often lack downstream navigability.
- Vanilla Minecraft is editable and physically consistent, but its default visual style and semantic block vocabulary are too far from realistic indoor perception.

The paper uses 3D semantic occupancy prediction as the bridge: a voxel occupancy grid can be translated naturally into Minecraft blocks and furniture templates.

## Key idea

World2Minecraft converts multi-view first-person observations into a semantic occupancy field, clusters object centers, retrieves matching Minecraft furniture templates, and emits executable Minecraft construction commands.

The paper then uses these reconstructed environments for two downstream resources:

- **MinecraftVLN**: a navigation dataset with Next-View and Next-Action prediction tasks.
- **MinecraftOcc**: a large synthetic semantic occupancy benchmark intended to expose generalization failures and augment real occupancy data.

## Method

### Real-to-Minecraft reconstruction

Given RGB images plus camera intrinsics/extrinsics, the pipeline first runs a monocular semantic occupancy predictor on each view:

```
O_mono^i = F_mono(I_i, K)
```

It then merges per-view occupancy grids into a scene-level semantic occupancy field using camera parameters:

```
O_scene = F_embodied({O_mono^i}, K, E)
```

The method converts the semantic grid to a binary occupancy grid, computes a local occupancy-density map with a 3D convolution kernel, thresholds candidate object centers, and clusters them with DBSCAN within each semantic class. For each object instance, it retrieves a matching furniture template and orientation by maximizing voxel IoU over discrete rotations. The chosen template is converted into Minecraft building commands.

### MinecraftVLN

The paper reconstructs validation scenes from EmbodiedOcc-ScanNet in Minecraft, manually refines a subset for fidelity, and adds community-built Minecraft scenes to increase scale and instruction complexity.

MinecraftVLN contains 3,801 QA-style items:

- 1,059 **Base** samples from reconstructed real-world scenes,
- 2,483 **Extend** samples from community-created scenes,
- and a **Combined** split merging both.

It defines two tasks:

- **Next-View Prediction**: instruction plus three historical images, predict the next view.
- **Next-Action Prediction**: instruction plus current view, predict the next navigation action.

### MinecraftOcc

MinecraftOcc is produced by an automated synthetic occupancy data pipeline. It contains 100,165 high-resolution images from 156 detailed indoor Minecraft scenes, with camera parameters and semantic occupancy labels. The paper maps 1,452 MinecraftOcc classes to 13 NYUv2-style categories for cross-dataset evaluation.

## Results

### MinecraftVLN

Fine-tuning Qwen2.5-VL models improves over no-training baselines on both Next-View and Next-Action. Examples from the table:

- Base / Next-Action: Qwen2.5-VL-7B rises from 0.3829 no-train accuracy to 0.8000 with SFT.
- Extend / Next-View: Qwen2.5-VL-3B rises from 0.2261 to 0.7087 with SFT.
- Combined / Next-View: Qwen2.5-VL-7B reaches 0.6753 with RFT, higher than its SFT result.

The paper also demonstrates Gemini-2.5-Pro controlling an agent in a reconstructed scene for the instruction "Go to the piano."

### MinecraftOcc

MinecraftOcc has better no-reference image-quality scores than the compared real datasets in the paper: NIQE 9.97 versus NYUv2 14.96 and OccScanNet 17.63; PIQE 45.23 versus 47.40 and 58.78; and much higher lightness variance.

Existing occupancy methods perform weakly on MinecraftOcc, especially at larger dataset scales. The paper interprets this as evidence that the dataset exposes generalization limits. When MinecraftOcc 8k is mixed into NYUv2 training for Symphonies, NYUv2 test IoU improves from 49.91 to 50.34 and mIoU from 29.70 to 29.91.

### Reconstruction comparison

Against LayoutGPT, I-Design, and LayoutVLM adapted through GPT-4o descriptions, World2Minecraft reports the best semantic integrity (0.913), visual realism score (6.145), scene completeness score (5.186), and aesthetic score (6.022), while keeping low out-of-bound rate (0.024) and collision count (0.2).

Manual refinement is much cheaper than building scenes from scratch: 70.38 seconds per scene versus 482.00 seconds, and 24.5 operations versus 340.00.

## Limitations

The paper repeatedly notes that reconstruction quality depends heavily on the occupancy predictor. Automated reconstructions were suboptimal enough that the authors manually refined selected scenes before building MinecraftVLN.

MinecraftVLN is not a full standard VLN benchmark in the R2R/RxR sense; its main tasks are next-view and next-action prediction plus a demonstration of live Minecraft control. The pipeline also inherits Minecraft-specific assumptions about voxelization, templates, and modded rendering.

Although MinecraftOcc is useful as synthetic data, the paper's own motivation is that sim-to-real gaps remain a core concern; improved image realism does not guarantee physical or semantic transfer to real robots.

## Open questions

- How far can occupancy-driven reconstruction scale before manual refinement becomes the bottleneck again?
- Can the MinecraftVLN tasks be extended from local next-action/view prediction to full closed-loop instruction following?
- Does training on MinecraftOcc improve real robotic navigation, or mainly occupancy prediction on indoor benchmarks?

## My take

World2Minecraft is useful because it treats simulation as something editable and taskable, not just photorealistic. The clever move is using semantic occupancy as the intermediate representation: it is coarse enough to become Minecraft structure, but semantic enough to preserve furniture and room layout.

For this wiki, the paper belongs next to simulation and benchmark work rather than the Berkeley topological-navigation lineage. Its most interesting link to VLN is data generation: it offers a way to create controllable indoor worlds where navigation tasks can be collected and edited cheaply.

## Related

- [[simworld-robotics]]: Both papers focus on simulation construction for robotics, but World2Minecraft emphasizes editable Minecraft environments from semantic occupancy rather than photorealistic urban simulation.
- [[vision-language-navigation-survey-taxonomy]]: World2Minecraft contributes a data-generation path for VLN-style tasks rather than a new navigation policy.
