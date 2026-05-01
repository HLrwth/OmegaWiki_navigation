---
title: "Modular semantic map systems with learned semantic priors outperform end-to-end learning for ObjectNav"
slug: "modular-semantic-maps-outperform-end-to-end-objectnav"
tags: [ObjectNav, semantic-map, modular-navigation, exploration, embodied-AI]
confidence: 0.88
status: supported
source_papers:
  - object-goal-navigation-using-goal-oriented
date_added: 2026-05-01
---

## Statement

A modular ObjectNav system (SemExp) with explicit episodic semantic maps and a learned long-term policy encoding object co-occurrence priors outperforms both end-to-end learning approaches and modular map-based methods without semantic priors, and generalizes to real robots.

## Evidence

- `{source: object-goal-navigation-using-goal-oriented, type: supports}` — Wins CVPR-2020 Habitat ObjectNav Challenge; outperforms end-to-end and non-semantic modular baselines; transfers to real robot.

## Counter-evidence

None recorded yet. Closed-vocabulary limitation restricts this claim to fixed object categories.

## Linked ideas

## Open questions

- Does this advantage persist when open-vocabulary foundation models replace closed-vocabulary detectors?
