---
title: "State Drift in Vision-Language Navigation"
aliases: ["VLN state drift", "progress drift", "memory drift"]
tags: [vision-language-navigation, video-llm, memory, long-horizon-vln]
maturity: emerging
key_papers: ["dual-anchoring-state-drift-vln"]
first_introduced: "2026"
date_updated: 2026-05-06
related_concepts: ["variable-length-episode-memory", "long-horizon-vln", "scene-graph"]
---

## Definition

State drift is the failure mode where a VLN agent's internal state stops matching the physical and linguistic state of the episode. Dual-Anchoring splits it into progress drift, where the agent cannot reliably separate completed from remaining instruction sub-goals, and memory drift, where the visual history no longer preserves the landmarks needed for future decisions.

## Intuition

Long context alone is a weak guarantee. A model can receive many frames and still forget which doorway it already passed or which clause of the instruction is still active. State anchoring adds explicit training targets for the state variables the agent must preserve.

## Variants

- **Instruction progress anchoring:** supervise the agent to produce a completed/pending view of the instruction.
- **Memory landmark anchoring:** supervise the history representation by reconstructing object-centric features for recently encountered landmarks.

## Key papers

- [[dual-anchoring-state-drift-vln]]

## My understanding

This concept is useful because it makes VLN memory errors testable. Instead of only measuring final success, it asks whether the agent's latent state is still aligned with instruction progress and with remembered landmarks.
