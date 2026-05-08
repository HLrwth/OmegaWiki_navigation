---
slug: walk-me-long-horizon-social-navigation
title: Walk With Me: Long-Horizon Social Navigation
arxiv_id: 2604.26839
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [social-navigation, outdoor-navigation, long-horizon, VLM, VLA, map-free, real-robot]
key_concepts: [map-free-social-navigation, omni-modal-goal-conditioning]
related_papers: [gnm-general-navigation-model-drive-any, vint-foundation-model-visual-navigation, nomad-goal-masked-diffusion-policies-navigation, citywalker-learning-embodied-urban-navigation-web, asyncshield-edge-adapter-vla, urbannav]
cited_by: []
---

# Walk With Me: Long-Horizon Social Navigation

## Problem

Walk With Me studies outdoor social navigation from high-level human instructions. The robot is not given a fixed coordinate goal. It may receive an abstract request such as "I want to go for a walk" or a delivery instruction, then must infer a real destination, plan a long route, and navigate socially around pedestrians, crossings, crowds, and traffic cues.

The paper argues that existing systems are poorly matched to this setting. HD-map pipelines are expensive and brittle at scale, while learned visual navigation policies are often indoor, short-horizon, or given low-level goal specifications.

## Key idea

The key idea is to decouple **where to go** from **how to walk there**, without requiring a pre-built HD map.

Walk With Me uses public map services only as lightweight semantic/geographic priors. A High-Level VLM grounds the user's intent into a concrete point of interest and coarse walking-route waypoints. During execution, an observation-aware router decides whether the current step is routine enough for a Low-Level VLA trajectory policy or safety-critical enough to require High-Level VLM reasoning and stop-and-wait behavior.

This is "map-free" in the paper's sense: no pre-built HD metric map, but still using GPS context and public POI/route APIs.

## Method

The pipeline has three stages.

**High-level semantic planning**

The High-Level VLM reads the user instruction, GPS context, and candidate POIs from a public map service. It proposes semantic destination categories, queries the map service, selects one concrete destination with a rationale, and retrieves a walking route. The route is resampled into coarse geo-referenced waypoints.

**Adaptive dual-policy navigation**

At each control step, the robot builds an observation tuple containing current RGB image, local pose estimate, recent trajectory history, and the next lookahead waypoint. A step-aware route instruction describes the upcoming segment.

The High-Level VLM outputs:

- a routing label: routine or complex,
- a decision: proceed or stop-and-wait,
- confidence and rationale.

If the decision is proceed, the Low-Level VLA predicts a short-horizon socially compliant trajectory from the image, route instruction, local goal, and trajectory history. If the scene is unsafe or confidence is low, the robot stops and re-queries after a fresh observation.

**Closed-loop execution**

The robot aligns yaw toward the intended travel direction, tracks the selected near-term target with SLAM feedback and its onboard low-level controller, updates pose/history/waypoint state, and repeats until reaching the destination or hitting a safety budget.

## Results

The system is evaluated outdoors on an Athena 2.0 Pro AGV with a forward RealSense D455, GPS, onboard SLAM, and remote H20 GPU inference.

The main experiment has 20 real-world trials: two application categories, two scenarios per category, five trials each.

| Task | Scenario | Success | SR | Main challenge |
|------|----------|---------|----|----------------|
| Last-mile delivery | Milk tea to Building B | 4 / 5 | 80% | Intent grounding and POI selection |
| Last-mile delivery | Package to Building A | 3 / 5 | 60% | Long-horizon route execution |
| Blind guidance | Go for a walk | 3 / 5 | 60% | Crossing safety reasoning |
| Blind guidance | Go shopping | 2 / 5 | 40% | Crowd and proximity handling |
| Average | all | 12 / 20 | 60% | - |

Last-mile delivery reaches 70% over 10 trials; blind guidance reaches 50% over 10 trials. The paper emphasizes that blind guidance is harder because the instruction is more open-ended and safety decisions are more conservative.

Ablations on the two delivery scenarios show both levels matter:

| High-Level VLM | Success / 10 | SR |
|----------------|--------------|----|
| Claude-Sonnet | 5 / 10 | 50% |
| Gemini-3-Flash | 4 / 10 | 40% |
| GPT-5 | 5 / 10 | 50% |
| Qwen3-VL-8B | 3 / 10 | 30% |
| RoboBrain 2.0 | 5 / 10 | 50% |
| MiMo-Embodied | 6 / 10 | 60% |

| Low-Level VLA | Success / 10 | SR |
|---------------|--------------|----|
| GNM | 2 / 10 | 20% |
| ViNT | 2 / 10 | 20% |
| NoMaD | 3 / 10 | 30% |
| CityWalker | 5 / 10 | 50% |
| SocialNav | 6 / 10 | 60% |

The low-level ablation is especially useful for this wiki: GNM/ViNT-style goal-conditioned navigation is not enough for outdoor social assistance without socially aware local control.

## Limitations

The paper names several limitations: dependence on public map-service reliability, GPS/localization noise, and robustness of VLM/VLA models in rare or highly dynamic social scenes.

The evaluation is real-world but small: 20 main trials and 10-trial ablations. It demonstrates feasibility, not yet mature reliability. The system also uses remote inference rather than fully onboard execution.

The "map-free" claim should be read carefully. It avoids HD maps, but it does rely on GPS and public map APIs for POIs and walking routes.

## My take

This is a practical bridge between visual navigation policies and real outdoor assistance. The most interesting piece is the router: it keeps routine motion in the low-level VLA, but asks a VLM to explicitly reason about crossings, crowds, and wait decisions.

The GNM/ViNT ablation is a healthy reality check for the Berkeley/Levine lineage. Foundation visual navigation policies transfer some capability, but social outdoor navigation needs destination grounding, route context, and social/safety behavior on top.

## Related

- [[gnm-general-navigation-model-drive-any]] and [[vint-foundation-model-visual-navigation]]: Used as low-level VLA baselines in the paper's ablation. They underperform social-navigation-specialized policies, showing the gap between general goal-conditioned navigation and human-centric outdoor assistance.
- [[citywalker-learning-embodied-urban-navigation-web]]: Used as a stronger low-level VLA baseline than GNM/ViNT/NoMaD in Walk With Me. Difference: CityWalker learns local urban waypoint navigation from web videos, while Walk With Me adds high-level intent grounding, route context, and social stop/proceed reasoning.
- [[asyncshield-edge-adapter-vla]]: Both papers separate high-level reasoning from safe low-level execution under real deployment constraints. AsyncShield adds an asynchronous safety adapter; Walk With Me uses High-Level VLM stop-and-wait routing.
- [[urbannav]]: Both address real outdoor navigation with human-scale routes. UrbanNav emphasizes web-scale street-view policy learning; Walk With Me emphasizes public-map intent grounding plus social safety.
- [[map-free-social-navigation]]: Concept page for the paper's problem setting.
