---
title: "OmniVLA: An Omni-Modal Vision-Language-Action Model for Robot Navigation"
slug: "hirose-et-al-2025-omnivla"
arxiv: ""
venue: "ICRA"
year: 2025
tags: [vla, robot-navigation, multi-modal, foundation-model, goal-conditioned, omni-modal]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "58ba0813023472994bc337be0ba7e6aa5caae3d6"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 21
keywords: ["OmniVLA", "VLA", "omni-modal", "goal conditioning", "navigation foundation model", "modality fusion", "OpenVLA", "OpenVLA-OFT", "action chunking"]
key_concepts: [omni-modal-goal-conditioning, cross-embodiment-navigation-foundation-model-feasible]
related_papers:
  - gnm-general-navigation-model-drive-any
  - vint-foundation-model-visual-navigation
  - nomad-goal-masked-diffusion-policies-navigation
  - learning-drive-anywhere-model-based-reannotation
  - lelan-learning-language-conditioned-navigation-policy
  - viking-vision-based-kilometer-scale-navigation
  - rapid-exploration-open-world-navigation-latent
  - hirose-et-al-2026-asyncvla
domain: Robotics
code_url: "https://omnivla-nav.github.io"
cited_by: []
---

## Problem

Most robotic navigation policies are trained for one goal representation at a time: a 2D goal pose, an egocentric goal image, a language instruction, or a specialized satellite-map objective. OmniVLA asks whether one navigation policy can handle these goal modalities and their combinations without giving up the cross-embodiment generalization that made GNM/ViNT useful.

## Key idea

OmniVLA trains a navigation VLA on **omni-modal goal conditioning**: 2D poses, egocentric goal images, natural language prompts, and combinations such as "go to this position while moving along the wall." It keeps the large pre-trained VLA prior, but adds modality-specific projection into a shared token space and randomized modality dropout so the policy learns to operate with whatever goal channels are present.

The language input is **open-set goal/behavior language**, not mainly turn-by-turn route text. The paper's language examples describe semantic targets, spatial relations, and behavioral constraints:

| Language style | Example pattern | How OmniVLA uses it |
|---|---|---|
| Semantic target / landmark | "Head to dark green couch behind the left white wall" | The text identifies the destination object or landmark, often with relational disambiguation. |
| Route-relevant landmark relation | entrance door after passing between pillars | The prompt can require using scene context, even when the target is not initially visible. |
| Behavior constraint combined with a 2D pose | move along a wall, move on grass, or move between two objects | The 2D pose says where to end up; language says how to behave on the way. |
| Step-by-step routing script | turn/move/stop command sequence | This is mostly **not** the target prompt style. The paper explicitly contrasts against methods that expect detailed route scripts. |

## Method

- **Backbone:** the main model is built on OpenVLA with a Llama-2 7B language backbone and DINOv2 + SigLIP visual features. The paper also implements a 50M **OmniVLA-edge** model based on ViNT-style navigation transformers for resource-constrained deployment.
- **OpenVLA vs OpenVLA-OFT:** the pretrained base is OpenVLA, but the action-output design is closer to OpenVLA-OFT. The paper explicitly says it follows OpenVLA-OFT for action output by adding a linear action head to the LLM output and generating a sequence of actions.
- **Goal encoders:** current egocentric images, egocentric goal images, 2D goal poses, and language prompts are projected into a shared token space for the LLM/action head.
- **Action chunking:** OmniVLA predicts an 8-step action chunk at 3 Hz, corresponding to about 2.4 seconds of future control. This is an OFT-like continuous action-head/chunking design rather than vanilla OpenVLA's original action-token output style.
- **Randomized modality fusion:** for each sample, the training code samples an available goal modality or modality combination and masks unused/unavailable modalities in attention.
- **Training mixture:** the dataset contains about 9,500 hours across 10 platforms. It combines the GNM mixture (62h, 6 platforms), LeLaN mixture (128.7h, 3 platforms), Frodobots-2K (700h, EarthRover Zero), and BDD-V (8,680h car video).

**Reannotation map.** The training mixture is not uniformly labeled:

| Data source | Action labels used by OmniVLA | Non-action labels/modalities | Why this choice matters |
|---|---|---|---|
| GNM mixture | Raw curated expert actions | 2D goal poses and egocentric goal images | Standard pose/image-goal navigation supervision; the paper says the raw actions are high-quality enough to use directly. |
| Frodobots-2K | MBRA-generated synthetic actions from [[learning-drive-anywhere-model-based-reannotation]] | Pose, egocentric image, and satellite-image modalities | Crowd-sourced teleoperation is broad but noisy, so MBRA cleans the action labels. Satellite images act as an extra map-like goal modality for evaluation/adaptation, testing whether OmniVLA can absorb a new goal representation beyond pose/image/language. |
| LeLaN mixture | [[nomad-goal-masked-diffusion-policies-navigation]] synthetic actions | Language prompts and object poses from [[lelan-learning-language-conditioned-navigation-policy]] | This is the language-grounding source; the object pose is auxiliary supervision for `Jobj`, not an inference-time goal modality. |
| BDD-V | Custom MBRA-style synthetic actions | Dashboard video plus GPS/pose traces | Raw car/GPS actions are imprecise, low-frequency, much faster than small-robot motion, and off-embodiment. |

- **MBRA intuition:** MBRA is model-based action relabeling, not just action filtering. Clean robot data anchors what feasible/safe small-robot motion looks like, while large passive/noisy data supplies diverse visual states. The reannotation model then infers robot-compatible action chunks for those states using navigation objectives, dynamics/kinematic constraints, smoothness, and collision avoidance. In that sense, it is close in spirit to learning "what action should this robot have taken here?" rather than trusting the originally logged command.
- **LeLaN object-pose loss:** LeLaN's action space is a sequence of virtual linear/angular velocity commands `(v, omega)`. In LeLaN, these velocities are rolled out through a differentiable robot kinematic model to produce virtual 2D poses, and the object-reaching loss penalizes the terminal rolled-out pose against the estimated object pose `pobj`. OmniVLA's appendix compresses this as `Jobj = (pobj - a_hat_N)^2`, masked on only for LeLaN samples; read `a_hat_N` as the terminal predicted motion/pose-like endpoint after the action chunk, not as a raw velocity being directly compared to a pose. `pobj` is auxiliary supervision, not an inference-time goal modality, and the loss is not language-embedding alignment.
- **BDD-V reannotation detail:** BDD-V is dashboard-mounted car video with GPS actions at 1 Hz, noisy GPS, and vehicle speeds far above the 0.5 m/s small-robot regime. OmniVLA adapts MBRA by training on GNM + BDD-V, applying the collision-avoidance objective only to GNM because car dashboards can create false collision points, constraining generated linear/angular velocities to 0.0-0.5 m/s and +/-1.0 rad/s, and enforcing a coaxial two-axle robot kinematic model.
- **Unspecified BDD-V target-pose conversion:** in standard MBRA, the model-based loss needs a relative future pose `p_g` from GPS/EKF poses. For BDD-V, raw car GPS displacement would be unreachable under the 0.0-0.5 m/s robot velocity limit, so the custom reannotation must rescale, clip, resample, or otherwise redefine the GPS-derived target pose/action target. The paper states the velocity and kinematic constraints, but does not give the exact conversion formula from BDD-V GPS traces to robot-feasible `p_g`.
- **Training details:** OmniVLA samples LeLaN:GNM:Frodobots:BDD-V at 4:1:1:1, trains OpenVLA on eight H100 GPUs with LoRA on roughly 5% of parameters, and uses action imitation plus LeLaN-specific object-reaching and smoothness objectives. One difference from the full OpenVLA-OFT recipe is the objective: OmniVLA writes the imitation loss as squared error over the N-step action reference, whereas OpenVLA-OFT emphasizes an L1 regression objective.

## Results

- In single-modality real-world evaluation, **OmniVLA** reaches language SR 0.73 and behavior-following 0.65, versus LeLaN 0.43/0.15, CoW 0.30/0.05, and CounterfactualVLA 0.33/0.45.
- On 2D pose goals, OmniVLA reports SR 0.95 and progress 0.98, above MBRA-pose at 0.86/0.92 and NoMaD at 0.33/0.47.
- On egocentric image goals, OmniVLA and OmniVLA-edge both report SR 1.00/progress 1.00, matching MBRA-image and exceeding ViNT 0.50/0.68 and NoMaD 0.63/0.77.
- OmniVLA-edge is much smaller but still strong: language SR 0.60, 2D pose SR 0.91, and egocentric image SR 1.00.
- The multi-modal training ablation for OmniVLA-edge shows that the omni-modal mixture generalizes across modalities better than single-modality training: language SR 0.60, 2D-pose SR 0.91, egocentric-image SR 1.00, and satellite-image SR 0.57.
- For composed goals, OmniVLA reaches SR 0.80 and behavior 0.60, outperforming OmniVLA-edge at 0.30/0.10 and matching or exceeding specialist baselines.
- The paper also reports fast adaptation: fine-tuning OmniVLA-edge with 1.2 hours of data improves satellite-goal SR from 0.57 to 0.83 and 2D-pose SR from 0.81 to 0.86.

## Limitations

- The main OpenVLA-based model is large, so the paper relies on a separate OmniVLA-edge model for practical edge deployment.
- Language remains the weakest modality: the conclusion explicitly says there is still room to improve both goal-reaching and instruction-following.
- Satellite imagery is treated as an adaptation target rather than a fully native modality in the main training setup.
- The paper evaluates real robots, but the tasks are still controlled relative to open-world deployment with crowds, traffic, and changing outdoor semantics.

OmniVLA should be read as a local omni-modal policy, not a full exploration/global-planning system. What extra structure is needed depends on the goal modality:

| Goal type | Needs topological image graph? | Still needs |
|---|---|---|
| Goal image | Yes, for long horizon | Stored route/image graph or subgoal sequence; otherwise a single distant goal image is not enough for exploration. |
| 2D goal pose | No | GPS/localization plus a target coordinate; relative pose can be recomputed as the robot moves. |
| Language | No explicit graph in OmniVLA evaluation | Language grounding from current observation/history, but not full semantic exploration with memory. |

## Open questions

- Can the VLA-scale model be made reactive enough without a separate edge architecture like [[hirose-et-al-2026-asyncvla]]?
- How much of the language performance gap is due to dataset quality versus model architecture?
- Can the same omni-modal recipe absorb topological memory or scene-graph state, rather than only goal modalities?

## My take

This is the clean successor to the GNM/ViNT line if you care about goal representations. GNM/ViNT unified navigation across robots and visual goals; OmniVLA keeps that cross-embodiment story but widens the goal interface to language, pose, image, satellite adaptation, and combinations.

Architecturally, I would not describe it as plain vanilla OpenVLA. It is better summarized as **OpenVLA backbone + OpenVLA-OFT-style continuous action head/chunking + navigation-specific omni-modal goal conditioning**. It borrows the OFT-style output form, but not the full OFT recipe exactly, since the paper uses an L2-style imitation loss rather than OFT's L1 regression objective. The caveat is latency: the paper's own edge model and the later AsyncVLA both exist because the strongest foundation model is too slow for reactive control.

## Related

- [[gnm-general-navigation-model-drive-any]]: OmniVLA reuses the GNM dataset mixture and inherits the cross-embodiment navigation objective, but moves from compact goal-conditioned navigation models to VLA-scale, multi-goal conditioning.
- [[vint-foundation-model-visual-navigation]]: OmniVLA-edge is explicitly built on the ViNT/NoMaD-style navigation transformer family, while the main OmniVLA uses OpenVLA to bring in language and internet-scale visual-language priors.
- [[nomad-goal-masked-diffusion-policies-navigation]]: OmniVLA uses NoMaD-generated action labels for the LeLaN data and follows NoMaD's lightweight token-averaging/action-head pattern in OmniVLA-edge.
- [[learning-drive-anywhere-model-based-reannotation]]: MBRA is OmniVLA's action-cleanup bridge from passive/noisy data into robot-compatible actions. Frodobots uses MBRA labels directly, and BDD-V gets a custom MBRA-style reannotation model because car data is off-embodiment.
- [[lelan-learning-language-conditioned-navigation-policy]]: LeLaN supplies the language-conditioned object-navigation mixture. OmniVLA keeps the LeLaN object-reaching objective but trains it inside a larger omni-modal VLA mixture.
- [[viking-vision-based-kilometer-scale-navigation]]: ViKiNG uses geographic hints for kilometer-scale navigation; OmniVLA treats satellite imagery as a modality/adaptation target in a unified VLA setting.
- [[rapid-exploration-open-world-navigation-latent]]: RECON appears inside the GNM mixture used by OmniVLA. The relation is data lineage rather than method equivalence: RECON learns latent goal exploration, while OmniVLA trains a supervised omni-modal policy.
- [[hirose-et-al-2026-asyncvla]]: AsyncVLA directly addresses OmniVLA's real-time deployment bottleneck by splitting slow VLA reasoning from fast onboard action adaptation.
- **OpenVLA-OFT** (arXiv:2502.19645): OmniVLA cites and follows OpenVLA-OFT for linear action-head sequence prediction and action chunking. Difference: OpenVLA-OFT is a general optimized fine-tuning recipe for VLA manipulation/control with parallel decoding, continuous actions, action chunking, and L1 regression; OmniVLA adapts the action-head/chunking idea inside a navigation model whose main novelty is omni-modal goal conditioning over pose/image/language.
- [[omni-modal-goal-conditioning]] (concept)
