---
slug: worldmap-bootstrapping-world-models
title: WorldMAP: Bootstrapping with World Models
arxiv_id: 2604.07957
s2_id: 
year: 2026
venue: 
importance: 1
status: landmark
maturity: 3
tags: [world-model, vln, trajectory-prediction, teacher-student, open-loop]
key_concepts:
  - world-model-supervision-for-navigation
  - navigation-world-model
  - open-vocabulary-perception
related_papers:
  - navigation-world-models
  - language-conditioned-world-modeling
  - gnm-general-navigation-model-drive-any
  - vint-foundation-model-visual-navigation
cited_by: []
---

# WorldMAP: Bootstrapping with World Models

## Problem

WorldMAP studies language-guided navigation from a single first-person observation, but the output is an image-plane trajectory rather than a closed-loop robot policy. The paper starts from a tension in current systems:

- VLMs can understand goals and scenes, but direct trajectory generation from one image is unstable.
- Generative world models can imagine plausible future views, but raw generated videos do not by themselves give a grounded navigation plan.

The question is how to turn imagined future observations into training signal for a smaller navigation model.

## Key idea

WorldMAP is a teacher-student framework. The teacher uses world-model-generated future videos to build a semantic-spatial memory, grounds the target and obstacles in that memory, plans in a projected BEV cost map, and converts the resulting path into trajectory pseudo-labels. The student then learns to predict trajectories directly from the original vision-language input.

So the paper's central claim is not "world models solve navigation directly." It is more specific: generated futures become useful when a teacher converts them into persistent 3D structure and planning-derived supervision.

## Method

The teacher pipeline has four main stages:

1. **Generate future views.** Multiple world-model streams imagine future first-person videos from the initial observation.
2. **Build semantic-spatial memory.** Depth Anything 3 estimates depth for generated frames, which are backprojected into a shared 3D scene. Each frame contributes visual features, captions, camera pose, and projected geometry.
3. **Ground target and obstacles.** CLIP retrieves memory frames relevant to the instruction. A VLM summarizes the goal and likely blockers. UniPixel segments target/obstacle regions, which are fused in 3D and projected to BEV.
4. **Plan a teacher trajectory.** The BEV map marks target, obstacles, unknown space, and traversal cost. A fast marching method planner produces a path from start to target, then smooths and resamples it into waypoint pseudo-labels.

The student is a lightweight vision-language trajectory model with a compact decoder and multi-hypothesis trajectory head. It is trained with best-of-K supervision: each hypothesis predicts waypoints, a confidence score, and direction consistency, and the loss selects the best matching hypothesis. At inference, the expensive teacher pipeline is not used; only the student predicts.

## Results

The paper evaluates on Target-Bench, where each example has first-person RGB, a language instruction, and a SLAM-estimated quadruped trajectory projected into the first image for 2D trajectory metrics. Lower is better for ADE, FDE, and normalized DTW.

Main reported results:

| Method | ADE | FDE | DTW_norm |
|--------|-----|-----|----------|
| GPT-5.4 | 94.65 | 150.52 | 66.49 |
| o3 | 112.14 | 177.27 | 57.30 |
| Gemini-3-Pro | 51.27 | 67.19 | **31.63** |
| Qwen3-VL-8B direct | 183.93 | 339.58 | 177.33 |
| InternVL3-14B direct | 123.33 | 218.19 | 115.01 |
| MindJourney | 152.41 | 250.17 | 84.84 |
| WorldMAP, Qwen3-VL-8B student | **42.06** | **38.87** | 31.95 |

Relative to the strongest competing ADE/FDE baseline in the table, Gemini-3-Pro, WorldMAP reduces ADE by 18.0% and FDE by 42.1%, while DTW is nearly tied. A key negative result is that MindJourney-style generated views alone do not help much; without grounding and planning, generated futures can be less useful than direct proprietary VLM predictions.

Ablations support the teacher-student claim:

- Qwen3-VL-4B WorldMAP remains strong at 45.07 ADE / 42.84 FDE / 33.56 DTW.
- Training on world-model pseudo-labels alone is weak, but combining ground-truth trajectories with usable world-model pseudo-labels gives the best results.
- Keeping only higher-quality pseudo-labels improves FDE further.

## Limitations

WorldMAP is not evaluated as a closed-loop robot policy. The benchmark measures projected 2D trajectory prediction from a single initial view, so success in Target-Bench does not prove that the method can recover from drift, update a map online, or handle collisions during execution.

The teacher also depends on several fallible components: future-video generation, monocular depth, open-vocabulary segmentation, CLIP retrieval, VLM obstacle proposals, and BEV planning assumptions. The paper's result is strongest as a supervised learning recipe, not as evidence that generated videos are already reliable enough for autonomous planning by themselves.

## My take

WorldMAP is a nice corrective to naive "just imagine the future" navigation. Its contribution is the conversion layer: generated video becomes useful only after being lifted into 3D, semantically grounded, and passed through an explicit planner.

In the lineage here, it sits beside navigation world models rather than replacing GNM/ViNT. GNM and ViNT learn robot action policies from real trajectories; WorldMAP uses imagined futures as pseudo-supervision for a trajectory predictor from one image and text.

## Related

- [[navigation-world-models]] studies generative future prediction as a planning model. WorldMAP uses generated futures offline as teacher evidence, then distills them into a smaller student.
- [[language-conditioned-world-modeling]] also conditions navigation world modeling on language, but trains world-model/policy models on a large LCVN dataset rather than using a world model as a pseudo-labeling teacher.
- [[gnm-general-navigation-model-drive-any]] and [[vint-foundation-model-visual-navigation]] learn cross-embodiment visual navigation policies; WorldMAP is narrower and open-loop, predicting a 2D target trajectory from the initial view.
