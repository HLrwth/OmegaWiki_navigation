---
slug: language-conditioned-world-modeling
title: Language-Conditioned World Modeling
arxiv_id: 2603.26741
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [world-model, language-conditioned-navigation, diffusion, dataset, open-loop]
key_concepts:
  - language-conditioned-open-loop-navigation
  - navigation-world-model
  - omni-modal-goal-conditioning
related_papers:
  - navigation-world-models
  - worldmap-bootstrapping-world-models
  - rapid-exploration-open-world-navigation-latent
  - gnm-general-navigation-model-drive-any
  - vint-foundation-model-visual-navigation
cited_by: []
---

# Language-Conditioned World Modeling

## Problem

This paper introduces language-conditioned visual navigation (LCVN): from only an initial egocentric observation and a natural-language instruction, predict a future navigation trajectory. The setting is open-loop. The agent does not receive a goal image, online feedback, or repeated observations during execution; language must shape both what future scene evolution is imagined and which actions are selected.

The authors position this as a bridge between visual navigation, instruction following, and navigation world models. Standard navigation world models predict future observations from actions, but they do not necessarily understand "go toward the red building" or "turn left after the stone wall." LCVN asks the world model to make language part of the dynamics.

## Key idea

The paper contributes both a dataset and model family:

- **LCVN Dataset:** 39,016 trajectories paired with 117,048 human-verified instructions, with three instruction styles per trajectory: concise, intricate, and landmark-based.
- **LCVN-WM:** a language-conditioned diffusion world model that predicts future latent observations from context, actions, instruction, time shift, and diffusion timestep.
- **LCVN-AC:** an actor-critic policy trained in the latent space of LCVN-WM, using imagined rollouts and an intrinsic alignment reward.
- **LCVN-Uni:** an autoregressive multimodal model that predicts next action and next observation together in one forward pass.

The core claim is that language conditioning improves both navigation and imagination, especially when instructions mention landmarks that constrain what the future should look like.

## Method

The dataset aggregates trajectories from Go Stanford, ReCon, SCAND, and HuRoN for train/in-domain validation, with TartanDrive reserved for the unseen split. Qwen-VL-2.5 segments trajectories into sub-scenes and drafts instructions, then experts verify and refine the language. The paper reports 28,813 training trajectories, 3,602 seen-validation trajectories, 1,500 unseen-validation TartanDrive trajectories, and 5,101 test trajectories.

**LCVN-WM** uses a latent diffusion transformer with diffusion forcing. It predicts future latent observations conditioned on:

- latent visual context,
- action sequence,
- frozen CLIP text instruction embedding,
- time shift,
- diffusion timestep.

Instruction enters through cross-attention inside DiT blocks. The model can generate imagined futures under a language goal.

**LCVN-AC** trains an actor-critic in the learned latent world. A CVAE provides latent plans from expert and learner encoders. The policy/value networks condition on latent state, instruction, and plan. The intrinsic reward measures alignment between predicted and expert latent rollouts, and the actor optimizes lambda-return with KL and instruction-alignment losses.

**LCVN-Uni** is an autoregressive multimodal model based on the Anole/Chameleon family. It tokenizes images with a VQ tokenizer, language with BPE, and actions into bins, then jointly predicts next observation and next action.

## Results

The paper evaluates navigation with ATE, RPE, and success rate, plus imagination quality with SSIM, PSNR, LPIPS, DreamSim, and long-horizon variants.

Representative navigation results:

| Method | Seen ATE / RPE / SR | Unseen ATE / RPE / SR | Test ATE / RPE / SR |
|--------|----------------------|------------------------|---------------------|
| Diamond + LCVN-AC k4 | 1.35 / 0.42 / 0.18 | 2.84 / 0.95 / 0.09 | 2.05 / 0.58 / 0.14 |
| NWM + LCVN-AC k4 | 0.75 / 0.24 / 0.28 | 2.17 / 0.73 / 0.12 | 1.33 / 0.42 / 0.21 |
| NWM(lang) + LCVN-AC | 0.72 / 0.26 / 0.29 | 2.21 / 0.70 / 0.13 | 1.31 / 0.44 / 0.22 |
| LCVN-Uni k2 | 0.36 / 0.11 / 0.42 | **1.21 / 0.47 / 0.27** | **0.65 / 0.22 / 0.36** |
| LCVN-WM + LCVN-AC k4 | **0.34 / 0.12 / 0.43** | 1.51 / 0.56 / 0.19 | 0.76 / 0.26 / 0.34 |

LCVN-WM + LCVN-AC is strongest on seen validation, while LCVN-Uni generalizes best to unseen and test splits. Removing instructions hurts both model families. For LCVN-Uni, k2 context is best overall; k4 adds more temporal context but trades off image-token resolution. For LCVN-WM, action conditioning matters most, followed by language and time conditioning, and all three help.

For imagination, LCVN-WM produces the best structural fidelity in several pixel/perceptual metrics, while LCVN-Uni is strongest on DreamSim. Landmark-based instructions perform best, suggesting that explicit visual anchors give the models more usable constraints than either very short commands or overly intricate descriptions.

## Limitations

LCVN is explicitly open-loop. It does not solve online closed-loop VLN with replanning, error recovery, map updates, or robot-local obstacle avoidance. The benchmark asks whether the model can predict a plausible language-conditioned future trajectory from the start, not whether it can execute robustly in a changing environment.

The dataset is also built from existing trajectory sources plus generated-and-verified instructions, so its coverage inherits the biases of those datasets. The unseen split helps, but real deployment would still need feedback, localization, and control layers.

## My take

This paper is important because it makes "language-conditioned world model" concrete: language is not just a goal label attached to a policy, but a condition on imagined future observations and action prediction.

It also clarifies a split in the 2026 world-model navigation literature. [[navigation-world-models]] focuses on action-conditioned visual prediction for planning; [[worldmap-bootstrapping-world-models]] uses generated futures as teacher supervision; this paper trains models whose futures and actions are directly shaped by language.

## Related

- [[navigation-world-models]] is the closest world-model predecessor in the wiki. LCVN extends the idea by making natural-language instruction a first-class condition.
- [[worldmap-bootstrapping-world-models]] also combines language and imagined futures, but uses world-model outputs to create pseudo-labels for a trajectory student rather than training an actor-critic inside the world model.
- [[rapid-exploration-open-world-navigation-latent]] contributes ReCon trajectories used by the LCVN dataset, but ReCon itself is an exploration/topological navigation system rather than a language-conditioned world model.
- [[gnm-general-navigation-model-drive-any]] and [[vint-foundation-model-visual-navigation]] learn closed-loop visual navigation policies across robot data; LCVN is more diagnostic and predictive, centered on open-loop language-conditioned trajectory imagination.
