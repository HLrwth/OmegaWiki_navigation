---
slug: singer-onboard-vln-drones
title: "SINGER: An Onboard Generalist Vision-Language Navigation Policy for Drones"
arxiv_id: 2509.18610
s2_id: "2dcc44f3e84f5bf7261140dfe76698fccba8efa1"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 4
year: 2025
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [uav, drone-navigation, VLA, open-vocabulary, gaussian-splatting, onboard-control]
key_concepts: [open-vocabulary-perception, language-conditioned-drone-navigation, semantic-gaussian-splatting]
related_papers: [vint-foundation-model-visual-navigation, visual-language-maps-robot-navigation, vision-language-navigation-uavs]
cited_by: []
---

# SINGER: Onboard Vision-Language Navigation for Drones

## Problem

SINGER targets open-vocabulary drone navigation using only onboard sensing and compute. The user gives a natural-language goal object, and the drone must fly toward the corresponding semantic target in an unseen environment without external pose estimation or map-based navigation.

The paper argues that VLA-style policy learning has been much more successful in manipulation than in UAV navigation because drones require real-time stabilization, large drone demonstration datasets are scarce, and onboard compute/pose estimation are much more constrained than for fixed-base or slow ground robots.

## Key idea

SINGER trains a lightweight closed-loop visuomotor drone policy from synthetic language-conditioned demonstrations. The data engine combines:

1. a photorealistic 3D Gaussian Splatting flight simulator enriched with CLIP semantics,
2. time-inverted RRT* trajectory generation rooted at language-grounded semantic object centroids,
3. MPC rollouts and domain randomization to synthesize robust observation-action demonstrations,
4. a small onboard policy that consumes CLIPSeg semantic heatmaps and outputs low-level drone motor commands.

This is not a map-building system. It is closer to a semantic query-seeking visual policy: at runtime CLIPSeg converts the camera image and language query into a semantic heatmap, and the learned policy flies using that visual feedback.

## Method

### Language-conditioned data synthesis

The simulator extends FiGS/SOUS-VIDE-style Gaussian Splatting flight simulation with CLIP semantic embeddings. A scene-specific semantic field maps 3D points into a CLIP-aligned embedding, so querying for a language object yields a point-cloud representation and centroid of that object in the 3DGS scene.

For each semantically significant object, SINGER builds a time-inverted RRT* tree rooted at the object centroid. Branches span free space outward from the semantic goal while avoiding collision bubbles around the sparse point cloud. The branches are smoothed with cubic splines and flown leaf-to-root by a robust MPC expert.

During data generation, the drone dynamics parameters are randomized within 30% of the real drone, and pose/velocity are perturbed every 2 seconds. The paper samples RGB images at 20 Hz, processes them with CLIPSeg, and stores the resulting semantic heatmaps with expert state/action labels.

### Policy

The policy is based on the SV-Net architecture from SOUS-VIDE, with image preprocessing changed from raw RGB to CLIPSeg patch-logit heatmaps. A history network first learns latent dynamics parameters such as mass and thrust coefficient. Then the feature extractor and action head are trained end-to-end on expert motor commands over 2-second trajectory chunks.

The dataset contains about 1,650 trajectories across 15 semantic queries in 5 3DGS environments, totaling 907,440 observation-action pairs. At inference, SINGER produces motor commands at 20 Hz. CLIPSeg is accelerated using ONNX/CUDA on a Jetson Orin Nano, reaching 12-13 Hz for image processing.

The policy normalizes semantic similarity against the highest score seen during flight, giving a simple memory of the strongest query match observed so far.

## Results

### Simulation

SINGER is evaluated in 90 simulated experiments with 10 rollouts each across six environments and nine semantic queries. The paper defines three difficulty levels:

- easy: training environment and training semantic queries,
- medium: training scenes and training queries, but unseen scene-query combinations,
- hard: unseen environment and unseen semantic queries.

In the easy setting, SINGER reaches the goal region 73% of the time and reaches within 1 m of the goal 92.7% of the time. Performance drops in harder settings, especially when the target is occluded or CLIPSeg does not reliably resolve the queried object.

### Hardware

The hardware platform is a 5-inch Lumenier cinewhoop drone with a Pixracer R15 Pro, Jetson Orin Nano, ZED Mini camera used as monocular RGB, and ARK Flow optical flow/range sensing. In the main hardware comparison, the environment and all three semantic queries are unseen during training.

SINGER with external true-north reaches within 1 m of the goal in 23/30 trials, or 76.67%, collides in 5/30 trials, and never loses sight of the correct semantic query. The CLIPSeg-centering baseline reaches within 1 m in 16/30 trials, collides in 8/30, and fails to track the correct semantic query in 5/30.

SINGER with fully onboard heading sensing, without external true-north, reaches within 1 m in 20/30 trials, or 66.67%, and collides in 5/30. The baseline could not run without externally provided true north because its velocity setpoint depended on a reliable world-frame heading.

The abstract summarizes the hardware gains as 23.33% higher average query reaching, 16.67% more time maintaining the query in view, and 10% fewer collisions than the velocity-controlled semantic guidance baseline.

## Limitations

The paper explicitly identifies collision avoidance as the main new challenge introduced by open-world deployment. SINGER is query-seeking and can fly too close to obstacles even when it keeps the target in view.

The method depends on CLIPSeg resolution and reliability. Low-resolution camera input and poor frame-to-frame segmentation of a semantic query are major failure sources.

The policy is limited to low-level guidance and control. It can seek a visible semantic query, but it does not perform hierarchical navigation over long sequences of subgoals by itself.

## Open questions

- Can SINGER be combined with a high-level planner that emits sequential semantic queries?
- Can obstacle avoidance be added without losing the speed and onboard-only deployment properties?
- How robust is the semantic 3DGS data engine for outdoor scenes with moving objects, lighting changes, and poor reconstruction?

## My take

SINGER is an important UAV-side counterpart to the ground-robot visual navigation lineage. It keeps the "foundation perception plus lightweight policy" flavor, but adapts the data engine and control loop to drones where real-time onboard control matters more than long-horizon graph search.

The most interesting detail is that SINGER does not try to run a giant VLA onboard. It distills language-conditioned semantic guidance into synthetic demonstrations and then flies a compact visuomotor controller.

## Related

- [[vint-foundation-model-visual-navigation]]: SINGER cites ViNT as a vision-language guidance/navigation precedent for UAV work. ViNT is a ground-robot visual navigation foundation model with subgoal search; SINGER is a drone-specific onboard visuomotor policy trained from semantic Gaussian Splatting demonstrations.
- [[visual-language-maps-robot-navigation]]: VLMaps builds a semantic spatial map for language-indexed robot navigation. SINGER deliberately avoids map construction and uses semantic heatmap feedback for onboard UAV control.
- [[vision-language-navigation-uavs]]: SINGER is part of the aerial VLN branch, but focuses on fully onboard, open-vocabulary query-seeking drone flight rather than benchmark-only instruction following.
