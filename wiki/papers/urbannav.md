---
slug: urbannav
title: "UrbanNav: Learning Language-Guided Urban Navigation from Web-Scale Human Trajectories"
arxiv_id: 2512.09607
s2_id: "214c815f3cb5f4a2e936e3f63fcd2b22aa7b6e87"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 5
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [VLN, urban-navigation, web-scale-data, language-guided-navigation, real-world-navigation]
key_concepts: [vision-language-navigation, web-scale-human-trajectory-learning, language-grounded-landmarks]
related_papers: [citywalker-learning-embodied-urban-navigation-web, vint-foundation-model-visual-navigation, navigation-world-models, gnm-general-navigation-model-drive-any]
cited_by: []
---

# UrbanNav: Learning Language-Guided Urban Navigation from Web-Scale Human Trajectories

## Problem

UrbanNav studies last-mile, language-guided urban navigation from egocentric RGB observations. The agent receives a free-form instruction such as "move to the tall building on the right side of the street", a current camera observation, and a short history of previous observations, then predicts a local trajectory toward the referenced landmark.

The paper's motivation is data scale. Real-world urban navigation has dynamic streets, pedestrians, traffic, night-time visual noise, ambiguous language, and landmarks that may be partly occluded or outside the initial view. Collecting robot demonstrations for that whole distribution is expensive, so the paper asks whether web-scale human walking videos can become robot-compatible navigation supervision.

## Key idea

UrbanNav is a concrete instance of [[web-scale-human-trajectory-learning]]: it turns in-the-wild city walking videos into language-conditioned robot navigation data. The key move is not to imitate every human video directly, but to filter and annotate them into a cleaner robot-compatible distribution:

1. use visual odometry to recover camera trajectories from walking videos,
2. filter out clips whose viewpoint or crowd density is unsuitable for forward-facing robots,
3. annotate stable reachable landmarks with language using a VLM,
4. train a local waypoint predictor conditioned on language and recent egocentric history.

The final dataset contains 47,008 filtered robot-compatible trajectories spanning 1,566 hours, with about 3 million landmark annotations. Before filtering, the paper reports 106,603 pose-labeled egocentric trajectories spanning 3,553 hours.

## Method

### Data pipeline

The paper segments raw human walking videos into roughly two-minute trajectory clips. It uses DPVO to estimate camera pose and trajectory labels. Since human head motion does not always match a robot's forward-facing camera, the pipeline applies robot-compatibility filters:

- remove trajectories with excessive pitch variation, using a 15 degree threshold,
- remove segments where movement direction and viewing direction diverge by more than 60 degrees,
- remove persistently crowded scenes using YOLOv10 pedestrian detections.

After filtering, landmarks are selected to be reachable, visually distinctive, and stable. Dynamic entities such as pedestrians and vehicles are excluded as landmarks. Qwen2.5-VL-72B detects and localizes candidate landmarks, outputs bounding boxes and names, and generates concise language descriptions; the authors also manually review and filter low-confidence or ambiguous annotations. The paper reports an average of 65 landmarks per trajectory and an average landmark description length of 17 words.

### Policy

The policy takes four inputs: the language instruction, the current visual observation, past visual observations, and the history frames' visual features. CLIP encodes the language instruction, DINOv2 encodes image frames, and both encoders are frozen. A FiLM module uses language features to modulate the current visual embedding. The language token, FiLM-modulated current visual features, and historical visual observations are fed to a Transformer.

The model predicts future egocentric waypoints for the next `k = 8` steps. It also predicts orientation, arrival status, and future visual features. The total training objective combines:

- waypoint regression loss for future position prediction,
- orientation loss for motion direction,
- binary arrival loss for deciding whether the goal has been reached,
- feature hallucination loss, an auxiliary L1 loss on future visual features.

Training samples are built by choosing an annotated landmark and language instruction as the goal, then sampling a starting frame 10 to 60 frames before the goal frame. The paper also samples near-goal frames as arrival cases so the model learns when to stop.

## Results

### Offline UrbanNav benchmark

UrbanNav is compared against NoMaD + CLIP, ViNT + CLIP, and LeLaN. The image-goal baselines are adapted by adding CLIP language features, while LeLaN's velocity output is adapted to waypoint regression.

On unseen validation environments, UrbanNav improves over all baselines:

| Method | AOE down | MAOE down | ADE down | MADE down |
|---|---:|---:|---:|---:|
| NoMaD + CLIP | 22.77 | 39.12 | 3.65 | 6.96 |
| ViNT + CLIP | 13.69 | 20.08 | 1.39 | 2.50 |
| LeLaN | 10.36 | 16.49 | 0.98 | 1.84 |
| UrbanNav | **9.22** | **14.99** | **0.88** | **1.67** |

### Real-world deployment

In unseen real-world urban tests, UrbanNav reaches 83.3% overall success, versus 62.5% for LeLaN, 45.8% for ViNT + CLIP, and 29.2% for NoMaD + CLIP. A variant trained only on real-world robot data, without web-scale pretraining, reaches 33.4%, which is the strongest evidence that the large filtered web video corpus is doing real work.

The paper breaks this down by lighting:

| Method | Overall | Day | Night |
|---|---:|---:|---:|
| UrbanNav trained only on real-world data | 33.4 | 41.7 | 25.0 |
| NoMaD + CLIP | 29.2 | 33.4 | 25.0 |
| ViNT + CLIP | 45.8 | 50.0 | 41.7 |
| LeLaN | 62.5 | 75.0 | 58.3 |
| UrbanNav | **83.3** | **91.7** | **75.0** |

### Robustness

UrbanNav is strongest in normal and noisy-language cases, but still degrades when the target is obstructed or initially outside the field of view:

| Method | Normal | Noisy | Obstructed |
|---|---:|---:|---:|
| UrbanNav trained only on real-world data | 62.5 | 25.0 | 12.5 |
| NoMaD + CLIP | 50.0 | 25.0 | 12.5 |
| ViNT + CLIP | 62.5 | 37.5 | 25.0 |
| LeLaN | 75.0 | 62.5 | 37.5 |
| UrbanNav | **100.0** | **87.5** | **62.5** |

Scaling the amount of web data from 300 to 1,500 hours consistently reduces orientation and distance error, with gains beginning to plateau around 1,200 hours. Ablations also show that FiLM language-vision fusion is important, and that feature hallucination helps in unseen environments when trained on the filtered robot-compatible dataset.

## Limitations

UrbanNav is still a local navigation policy. The obstructed-target result, 62.5% success, is much lower than the normal and noisy-language cases because the policy is not designed for long-term exploration when the target is initially invisible.

The web-video pipeline depends on visual odometry quality and VLM landmark annotation quality. The paper mitigates this with short temporal windows, filtering, and manual review, but it does not remove the need for careful data curation.

The real-world evaluation is compelling but still narrow compared with the full distribution of city navigation. It evaluates local landmark-reaching, not full city-scale route planning with map-level language instructions.

## Open questions

- How far can the web-video scaling curve go once the plateau around 1,200 hours is reached?
- Can the local policy be combined with topological memory or map-level planning for targets outside the current visual neighborhood?
- How much of the gain comes from web-scale appearance diversity versus the explicit language-landmark annotation?

## My take

UrbanNav is a clean example of "data engine first" robotics. It does not propose a radically new controller; it makes web video usable for robot navigation by enforcing the right compatibility filters and by grounding instructions in stable landmarks. That makes it a useful bridge between the Berkeley image-goal navigation lineage and newer language-conditioned navigation work.

The comparison to ViNT + CLIP is especially useful for this wiki: adding text features to an image-goal policy helps, but UrbanNav's full pipeline is stronger because the data itself is language-landmark structured.

## Related

- [[citywalker-learning-embodied-urban-navigation-web]]: UrbanNav explicitly follows CityWalker-style short-window visual-odometry supervision from web walking videos. Difference: CityWalker is point-goal urban navigation, while UrbanNav filters robot-compatible clips and adds language-grounded landmark instructions.
- [[vint-foundation-model-visual-navigation]]: UrbanNav compares against a ViNT + CLIP adaptation. ViNT is an image-goal foundation navigation model with temporal context and diffusion subgoals; UrbanNav changes the supervision source to language-grounded web walking videos and directly evaluates real-world language-guided landmark reaching.
- [[gnm-general-navigation-model-drive-any]]: UrbanNav's related work cites GNM-style real-world navigation models as examples of policies trained from manually collected robot datasets. UrbanNav differs by mining human walking videos at web scale, then filtering them into robot-compatible trajectories.
- [[navigation-world-models]]: UrbanNav cites navigation world model style work as another route to navigation generalization. The difference is that UrbanNav predicts local waypoints directly from language and history, while Navigation World Models learn future video/action dynamics for planning or trajectory ranking.
