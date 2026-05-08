---
title: "Frequency-Guided Token Caching"
aliases: ["frequency-domain token caching", "spectral token reuse", "FreqCache"]
tags: [VLN, acceleration, token-caching, frequency-domain, deployment]
maturity: emerging
key_papers:
  - freqcache-accelerating-embodied-vln
date_updated: 2026-05-06
related_concepts:
  - navigation-world-model
---

## Definition

Frequency-guided token caching uses frequency-domain properties of the visual stream to decide which visual tokens can be reused across navigation steps.

## Why it matters

Embodied VLN/VLA models repeatedly process similar first-person views. Reusing visual tokens can reduce latency, but naive visual matching fails when robot motion shifts image patches or when small edge changes matter for collision avoidance.

[[freqcache-accelerating-embodied-vln]] uses three spectral signals:

- FFT amplitude/phase for viewpoint-shift-aware alignment.
- DCT high-frequency energy to force refresh around edge-rich patches.
- Spectral entropy to adapt the cache budget to scene complexity.

## Open questions

The concept is promising for deployment, but still needs broader validation across robot platforms, camera geometries, model architectures, and real-time control loops.
