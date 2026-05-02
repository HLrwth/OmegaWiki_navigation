---
slug: navigation-world-model
name: "Navigation World Model"
aliases: [NWM, world model for navigation, predictive navigation model]
maturity: emerging
part_of: []
key_papers:
  - navigation-world-models
tags: []
---

## Overview

A Navigation World Model is a generative model that predicts future visual observations given past observations and navigation actions. It enables trajectory planning by simulation — evaluating potential paths without physically executing them — and supports flexible constraint incorporation during planning.

## Key properties

- Controllable video prediction conditioned on actions
- Enables model-predictive control (MPC) for navigation
- Can rank trajectories from external policies
- Generalizes to unknown environments from single images

## Notes

NWM (Bar et al., 2025) introduced CDiT, a Conditional Diffusion Transformer that scales to 1B parameters with linear context complexity.
