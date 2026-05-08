---
title: "CityWalker: Learning Embodied Urban Navigation from Web-Scale Videos"
slug: "citywalker-learning-embodied-urban-navigation-web"
arxiv: "2411.17820"
doi: "10.1109/CVPR52734.2025.00645"
venue: "CVPR"
year: 2025
tags: [urban-navigation, web-scale-data, visual-navigation, imitation-learning, point-goal-navigation, real-world-navigation]
importance: 4
date_added: 2026-05-07
source_type: pdf
s2_id: "c4452cb3930ee13f506eae735d7aa0caff4a3cb3"
citation_count: 38
citation_source: "Semantic Scholar"
citation_checked: 2026-05-08
keywords: [CityWalker, embodied urban navigation, web-scale videos, visual odometry, DPVO, point-goal navigation, action pseudo-labels, MAOE]
key_concepts: [web-scale-human-trajectory-learning]
related_papers:
  - gnm-general-navigation-model-drive-any
  - vint-foundation-model-visual-navigation
  - nomad-goal-masked-diffusion-policies-navigation
  - lelan-learning-language-conditioned-navigation-policy
  - urbannav
  - walk-me-long-horizon-social-navigation
domain: Robotics
code_url: "https://ai4ce.github.io/CityWalker/"
cited_by:
  - urbannav
  - walk-me-long-horizon-social-navigation
  - omninav-unified-framework-prospective-exploration-visual
  - navitrace-evaluating-embodied-navigation
---

## Problem

CityWalker targets **embodied urban navigation**: a mobile agent must move between GPS-style waypoint goals in real public urban spaces, where sidewalks, crossings, pedestrians, traffic lights, detours, and changing weather make the local action choice much harder than simulator point-goal navigation.

The paper argues that collecting enough expert robot teleoperation data for this distribution is too expensive and too narrow. Existing GNM/ViNT/NoMaD-style navigation policies are useful baselines, but they are mostly trained on suburban, off-road, indoor, or simpler outdoor data, so they do not cover the dynamic social rules and critical maneuvers of dense city navigation.

## Key idea

Use abundant **web-scale city walking and driving videos** as imitation data. Instead of prompting a VLM to label actions, CityWalker runs visual odometry, specifically DPVO in the paper, to recover local relative poses from egocentric videos. Those VO-derived poses become noisy but scalable action supervision.

The central bet is that VO may drift globally, but within a short window it gives good enough relative motion labels for local navigation. With enough data, these noisy local labels teach urban navigation behaviors that are hard to hand-code or simulate.

## Method

| Component | CityWalker design |
|---|---|
| Task | Point-goal urban navigation between consecutive waypoints from a navigation tool, rather than language or image-goal navigation. |
| Inputs | Past RGB observations, past positions/trajectory, and current target waypoint coordinate. The paper typically uses 5 past steps. |
| Outputs | A 5-step future action waypoint sequence plus an arrival prediction. |
| Video labels | DPVO extracts relative pose/action labels from city walking videos; actions are normalized by average step length to reduce scale ambiguity across walking/driving/robot embodiments. |
| Data scale | The appendix says the sourced city walking/driving videos total 2,522 hours, with 2,000 hours used for training. |
| Robot data | 15 hours of Unitree Go1 teleoperation data in New York City: 6 hours for fine-tuning and 9 hours for offline testing. |
| Model | Frozen DINOv2/ViT-B/14 image features, trainable coordinate encoder, Transformer, action head, and arrival head. |
| Training losses | L1 action loss, orientation loss using negative cosine similarity, arrival BCE loss, and feature hallucination loss against future-frame tokens. |

## Results

### Offline expert-data benchmark

CityWalker is evaluated on critical urban scenarios such as turns, crossings, detours, proximity, and crowds. Lower L2/MAOE is better; higher arrival is better.

| Method | Train/eval setting | Mean L2 down | Mean MAOE down | Mean arrival up |
|---|---|---:|---:|---:|
| GNM | fine-tuned | 1.22 | 16.2 | 68.6 |
| ViNT | fine-tuned | 1.30 | 16.5 | 70.5 |
| NoMaD | fine-tuned | 1.39 | 19.1 | 68.6 |
| CityWalker | zero-shot | 1.34 | 16.5 | 79.1 |
| CityWalker | fine-tuned | **1.11** | **15.2** | **81.8** |

### Real-world deployment

The robot is a Unitree Go1 deployed in unseen New York City urban environments, with 50-100 m target distances.

| Method | All SR | Forward | Left turn | Right turn |
|---|---:|---:|---:|---:|
| ViNT zero-shot | 37.7 | 62.5 | 0.0 | 50.0 |
| ViNT fine-tuned | 57.1 | 100.0 | 25.0 | 25.0 |
| NoMaD zero-shot | 42.9 | 75.0 | 16.7 | 28.6 |
| CityWalker fine-tuned | **77.3** | **100.0** | **62.5** | **66.7** |

### Scaling observations

- Zero-shot performance improves as video training data increases.
- With more than 1,000 hours of videos, zero-shot CityWalker outperforms fine-tuned ViNT in the paper's MAOE plot.
- Driving-only video training is roughly comparable to zero-shot baselines, but mixing driving and walking videos helps a lot: 250 hours of mixed data nearly matches 1,000 hours of walking-only data.
- The ablation says fine-tuning gives the clearest MAOE improvement; orientation loss and feature hallucination are marginal on the limited test set, though feature hallucination improves training curves and remains useful after fine-tuning.
- Backbone choice is flexible: the appendix reports similar MAOE/L2 across EfficientNetB0, ResNet50, DINOv2, ResNet34, and ViNT-style variants, with EfficientNetB0 giving much faster laptop inference.

## Limitations

- The system depends on GPS/location quality during deployment; the paper explicitly says naive iPhone location noise can hurt performance.
- VO labels are noisy and scale ambiguous. CityWalker mitigates this with short temporal windows and normalization, but the quality still depends on the video/VO pipeline.
- It is a local waypoint-to-waypoint policy, not a full city route planner. The paper assumes navigation tools provide accurate intermediate waypoints.
- The learned policy is not language-conditioned. It handles waypoint goals, while later work such as [[urbannav]] adds language-grounded landmark goals.
- Critical scenarios are underrepresented: for example, detours are only about 6% of the offline dataset, and the paper notes weaker detour performance.

## Open questions

- How much more does performance improve beyond 2,000 hours of web video?
- Can VO pseudo-labeling be combined with MBRA/NoMaD-style action relabeling to reduce embodiment mismatch further?
- How should web-video pipelines filter out unsafe social behavior rather than merely imitating common behavior?
- Can CityWalker-style point-goal urban navigation be combined with language and topological memory for longer routes?

## My take

CityWalker is an important bridge between the Berkeley-style visual navigation foundation model lineage and later web-scale urban navigation work. It is less semantically rich than LeLaN or UrbanNav, but its data-labeling choice is beautifully pragmatic: use VO, not expensive VLM action prompting, to get cheap local action labels at scale.

The key thing to remember is that CityWalker is **not** solving language-guided route following. It solves local urban waypoint navigation, and its contribution is making large web video useful for that setting. That is why UrbanNav naturally follows it: same web-video/VO idea, but with robot-compatibility filtering and language-grounded landmarks.

## Related

- [[gnm-general-navigation-model-drive-any]]: CityWalker compares against fine-tuned GNM and frames GNM-style manually collected robot datasets as too limited for dense urban dynamics. Difference: CityWalker mines web walking/driving videos and trains a point-goal urban policy from VO pseudo-actions.
- [[vint-foundation-model-visual-navigation]]: CityWalker builds on the ViNT/NoMaD architecture family and compares against ViNT zero-shot/fine-tuned baselines. Difference: ViNT is image-goal foundation navigation; CityWalker uses target coordinates and urban web-video action labels.
- [[nomad-goal-masked-diffusion-policies-navigation]]: CityWalker compares against NoMaD in offline and real-world urban tests. Difference: NoMaD uses goal-masked action diffusion for image-goal/exploration, while CityWalker predicts coordinate-conditioned waypoints for urban route segments.
- [[lelan-learning-language-conditioned-navigation-policy]]: CityWalker calls LeLaN a concurrent, closely related work. Difference: LeLaN uses VLM prompting and pretrained navigation models to generate labels for language-conditioned object navigation; CityWalker uses VO pseudo-labels for scalable point-goal urban navigation.
- [[urbannav]]: UrbanNav explicitly follows CityWalker-style short-window VO supervision, but adds robot-compatibility filtering and language-grounded landmarks for language-guided urban navigation.
- [[walk-me-long-horizon-social-navigation]]: Walk With Me uses CityWalker as a low-level VLA baseline; CityWalker is stronger than GNM/ViNT/NoMaD there, but still below the paper's social-navigation-specialized policy.
- [[web-scale-human-trajectory-learning]] (concept)
