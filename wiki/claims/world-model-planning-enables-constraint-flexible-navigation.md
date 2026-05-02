---
slug: world-model-planning-enables-constraint-flexible-navigation
statement: "A generative world model trained on egocentric navigation videos enables constraint-flexible trajectory planning that outperforms fixed supervised navigation policies."
tags: [world-model, planning, navigation, diffusion, flexibility]
confidence: 0.80
status: supported
source_papers:
  - slug: navigation-world-models
    relation: supports
---

## Evidence

- source: navigation-world-models
  type: supports
  notes: NWM achieves SOTA standalone navigation performance using MPC-based planning with CDiT, and enables dynamic constraint incorporation not possible with fixed supervised policies.

## Linked ideas

## Notes

World models for navigation represent a significant shift from end-to-end supervised learning to model-based planning, enabling test-time adaptation to new constraints.
