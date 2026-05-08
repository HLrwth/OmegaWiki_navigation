---
slug: language-conditioned-open-loop-navigation
name: "Language-Conditioned Open-Loop Navigation"
aliases: [LCVN, language-conditioned visual navigation, instruction-conditioned trajectory prediction]
maturity: emerging
part_of:
  - navigation-world-model
  - omni-modal-goal-conditioning
key_papers:
  - language-conditioned-world-modeling
tags: [language-conditioned-navigation, world-model, trajectory-prediction, dataset]
---

## Overview

Language-conditioned open-loop navigation predicts a future trajectory from an initial egocentric observation and a natural-language instruction, without online observations or feedback during execution. The instruction is treated as a constraint on both future visual imagination and action prediction.

## Why it matters

This setting isolates whether a model understands how language should shape navigation dynamics. It is weaker than closed-loop VLN as a deployment setting, but useful for testing whether models can imagine and choose trajectories that match landmarks, turns, and semantic goals.

## Key paper

- [[language-conditioned-world-modeling]]: introduces the LCVN dataset and compares a language-conditioned diffusion world model plus actor-critic policy against an autoregressive multimodal model that jointly predicts observations and actions.

## Open questions

Open-loop prediction must eventually be connected to closed-loop recovery: a model that predicts the right route from the start may still fail when the real observation diverges from the imagined future.
