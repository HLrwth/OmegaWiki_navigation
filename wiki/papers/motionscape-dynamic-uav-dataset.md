---
slug: motionscape-dynamic-uav-dataset
title: "MotionScape: A Large-Scale Real-World Highly Dynamic UAV Video Dataset for World Models"
arxiv_id: 2604.07991
s2_id: "8e0aee5a2cb3d5e1978c1c7803d169d6fbfbd345"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 0
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [uav, world-model, video-dataset, 6dof-motion, aerial-video, controllable-generation]
key_concepts: [navigation-world-model, high-dynamic-uav-world-model-data]
related_papers: [navigation-world-models]
cited_by: []
---

# MotionScape: Dynamic UAV Dataset

## Problem

MotionScape targets a data gap for world models. Current video/world-model datasets mostly contain restricted 2.5D motion: autonomous driving is ground-constrained, human egocentric video is comparatively smooth, and robot datasets often stay inside small workspaces.

UAV footage has much richer 6-DoF motion: rapid dives, rotations, large viewpoint shifts, and open-world scene coverage. The paper argues that current world models struggle under these dynamics because their training priors lack this motion distribution.

## Key idea

MotionScape is a real-world UAV video dataset for high-dynamic world modeling. It combines:

- over 30 hours of 4K UAV-view video,
- more than 4.5M frames,
- recovered 6-DoF relative camera trajectories,
- fine-grained semantic captions and weather/environment metadata.

The goal is to give world models both semantic descriptions and geometric camera-motion supervision.

## Method

The data pipeline starts from manually screened UAV videos and then applies four automated stages:

1. **CLIP coarse filtering** removes residual non-target content such as title screens, black frames, talking heads, and third-person drone shots.
2. **TransNetV2 temporal segmentation** splits videos into coherent clips and discards very short clips.
3. **GPT-4o mini semantic annotation** labels valid flight clips with weather, short environment description, and a motion-focused caption.
4. **DROID-SLAM pose recovery** estimates relative 6-DoF camera trajectories and filters unstable tracks.

The paper emphasizes that monocular DROID-SLAM does not recover absolute global scale, but relative temporal motion and viewpoint-change patterns are the important supervision for world models.

## Results

### Motion distribution

MotionScape has much higher mean optical-flow magnitude than existing real UAV datasets:

| Dataset | Mean flow magnitude |
|---|---:|
| Zurich Urban MAV | 4.416 |
| UAVid | 9.745 |
| VisDrone | 12.663 |
| TartanAir | 41.856 |
| MotionScape | 36.630 |

This puts MotionScape close to the deliberately high-dynamic synthetic TartanAir while preserving real-world UAV video.

### World-model evaluation

The paper evaluates NVIDIA Cosmos 2.5-2B in Video2World continuation with 200 input frames and a 77-frame target segment. No post-training is applied. Three conditioning strategies are tested:

| Conditioning | PSNR up | SSIM up | LPIPS down | Warp error down | FVD down |
|---|---:|---:|---:|---:|---:|
| No conditioning | 13.433 | 0.739 | 0.482 | 0.019 | 96.256 |
| Caption | 13.292 | 0.724 | 0.492 | 0.022 | 96.905 |
| Pose | 13.487 | 0.742 | 0.486 | 0.021 | 96.762 |

Caption and pose conditioning do not clearly improve over the uncontrolled baseline. Qualitatively, Cosmos preserves rough motion trends but loses fine details, blurs local structures, and struggles with spatial texture under large viewpoint changes.

## Limitations

The pose trajectories are recovered, not ground-truth, and monocular scale is ambiguous. This is acceptable for relative motion supervision but limits metric robotics use.

The TeX source still contains placeholder-like values in the CLIP filtering description, such as `xx fps` and `xx%`, so the exact filtering thresholds/counts are not fully specified in the available source.

The generation experiments are diagnostic rather than a full training study: Cosmos 2.5-2B is evaluated without post-training, so the paper shows current limitations more than it proves dataset-driven improvement.

## Open questions

- Does training or fine-tuning a world model on MotionScape improve controllable UAV prediction beyond the no-post-training Cosmos diagnostic?
- How robust are DROID-SLAM poses under the most aggressive UAV maneuvers?
- Can the dataset support planning for UAV navigation, not just video continuation?

## My take

MotionScape is relevant to navigation because it attacks the data side of world modeling. If navigation world models are going to plan through imagined future views for aerial robots, they need data where the camera actually moves like an aerial robot.

The most important result is negative: simply handing captions or relative poses to a strong model does not solve high-dynamic continuation. The missing piece is likely training distribution, not just inference-time conditioning.

## Related

- [[navigation-world-models]]: NWM uses predictive video models for navigation planning. MotionScape supplies the kind of high-dynamic UAV video and camera-motion data that aerial navigation world models would need.
