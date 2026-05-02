---
title: "Omni-Modal Goal Conditioning"
aliases: ["multi-modal goal conditioning", "flexible goal modality"]
tags: [vla, robot-navigation, multi-modal, goal-conditioned]
maturity: active
key_papers: ["hirose-et-al-2025-omnivla"]
first_introduced: "2025"
date_updated: 2026-04-30
related_concepts: ["open-vocabulary-perception"]
---

## Definition

Training navigation policies to accept multiple goal modalities (language descriptions, goal images, 2D/3D coordinates) simultaneously, using modality fusion strategies so the policy remains robust to missing or variable input types.

## Intuition

Real-world navigation goals are naturally expressed in different modalities depending on context. Training on all modalities jointly, with random dropout, forces the policy to develop unified representations that can leverage any available information.

## Known limitations

Large models required to handle diverse modalities. Modality combinations may not always outperform best single modality.

## Key papers

- [[hirose-et-al-2025-omnivla]]

## My understanding

A key ingredient for building versatile robot foundation models. The randomized modality dropout training strategy is simple but effective.
