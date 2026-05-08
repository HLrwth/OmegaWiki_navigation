---
title: "Omni-Modal Goal Conditioning"
aliases: ["multi-modal goal conditioning", "flexible goal modality"]
tags: [vla, robot-navigation, multi-modal, goal-conditioned]
maturity: active
key_papers: ["hirose-et-al-2025-omnivla", "hirose-et-al-2026-asyncvla", "fsunav-fast-safe-universal-navigation", "film-nav-efficient-vlm-adaptation", "reasonnavi-global-map-reasoning"]
first_introduced: "2025"
date_updated: 2026-05-06
related_concepts: ["open-vocabulary-perception"]
---

## Definition

Training navigation policies to accept multiple goal modalities (language descriptions, goal images, 2D/3D coordinates) simultaneously, using modality fusion strategies so the policy remains robust to missing or variable input types.

## Intuition

Real-world navigation goals are naturally expressed in different modalities depending on context. Training on all modalities jointly, with random dropout, forces the policy to develop unified representations that can leverage any available information.

In [[hirose-et-al-2025-omnivla]], this means sampling among language, 2D pose, egocentric goal image, satellite-image adaptation, and modality combinations, then masking unused goal tokens during training. [[hirose-et-al-2026-asyncvla]] keeps this goal interface but changes the control architecture so a slow VLA can be paired with a fast onboard adapter.

In goal-oriented navigation, this also appears in non-end-to-end systems. [[fsunav-fast-safe-universal-navigation]] handles object-category, instance-image, text-target, and open-vocabulary goals through a VLM semantic layer, while [[film-nav-efficient-vlm-adaptation]] trains a frontier-selection VLM on ObjectNav, OVON, and ImageNav examples so language and image goals share one high-level decision interface. [[reasonnavi-global-map-reasoning]] handles object, image, and text goals by mapping each modality into a global room/node selection problem over a top-down map.

## Known limitations

Large models required to handle diverse modalities. Modality combinations may not always outperform best single modality.

## Key papers

- [[hirose-et-al-2025-omnivla]]
- [[hirose-et-al-2026-asyncvla]]
- [[fsunav-fast-safe-universal-navigation]]
- [[film-nav-efficient-vlm-adaptation]]
- [[reasonnavi-global-map-reasoning]]

## My understanding

A key ingredient for building versatile robot foundation models. The randomized modality dropout training strategy is simple but effective.
