---
title: "UAV Vision-Language Navigation"
aliases: ["UAV-VLN", "drone VLN", "aerial vision-language navigation"]
tags: [UAV, VLN, drone-navigation, embodied-ai]
maturity: emerging
key_papers:
  - vision-language-navigation-uavs
  - singer-onboard-vln-drones
date_updated: 2026-05-06
related_concepts:
  - navigation-world-model
  - high-dynamic-uav-world-model-data
---

## Definition

UAV-VLN is language-guided navigation for aerial robots operating in continuous 3D environments.

## Why it matters

Compared with ground VLN, UAV-VLN adds 6-DoF motion, flight safety constraints, onboard compute limits, stronger sim-to-real gaps, and outdoor/GPS-denied deployment settings.

[[vision-language-navigation-uavs]] surveys this field, while [[singer-onboard-vln-drones]] gives a concrete onboard open-vocabulary drone navigation system.

## Open questions

The main open problems are real-world robustness, onboard foundation-model deployment, high-dynamic world-model data, and scalable multi-UAV or air-ground coordination.
