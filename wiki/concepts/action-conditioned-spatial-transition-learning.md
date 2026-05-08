---
title: "Action-Conditioned Spatial Transition Learning"
aliases: ["spatial activation", "transition-aware VLM adaptation", "dynamic spatial awareness"]
tags: [VLN, VLM, transition-learning, curriculum-learning]
maturity: emerging
key_papers:
  - spaact-spatially-activated-transition-learning
date_updated: 2026-05-06
related_concepts:
  - navigation-world-model
  - variable-length-episode-memory
---

## Definition

Action-conditioned spatial transition learning trains a navigation model to understand how ego-actions change future observations, and to infer which actions caused past visual transitions.

## Why it matters

VLM pretraining often builds strong static semantic recognition but weaker embodied transition understanding. In VLN, the agent must know not only what it sees, but how the scene will change after turning or moving.

[[spaact-spatially-activated-transition-learning]] implements this with Action Retrospection and Future Frame Selection, then stabilizes training with the TriPA curriculum.

## Open questions

The approach improves implicit transition reasoning, but it does not guarantee explicit metric geometry or robust real-world transfer under different camera/robot embodiments.
