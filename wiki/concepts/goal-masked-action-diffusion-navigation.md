---
slug: goal-masked-action-diffusion-navigation
name: "Goal-Masked Action Diffusion Navigation"
aliases: [goal-masked diffusion policy, action diffusion for navigation, NoMaD-style navigation policy]
maturity: emerging
part_of:
  - topological-map
key_papers:
  - nomad-goal-masked-diffusion-policies-navigation
tags: [visual-navigation, diffusion-policy, exploration, goal-conditioned-navigation]
---

## Overview

Goal-masked action diffusion navigation trains one local navigation policy to operate in both goal-conditioned and goal-free modes. A mask controls whether the goal token is visible to the policy; an action-diffusion decoder then generates a future action sequence conditioned on the resulting visual context.

## Why it matters

Exploration has multimodal local choices: at an intersection, both left and right can be valid, while straight may collide. A regression policy often averages those modes. Action diffusion can represent several plausible collision-free futures without a separate subgoal-image generator.

## Key paper

- [[nomad-goal-masked-diffusion-policies-navigation]]: introduces the NoMaD architecture, combining ViNT-style visual context, attention-based goal masking, and diffusion over action sequences.

## Open questions

The mechanism is local and still usually paired with a topological graph for long-horizon planning. A useful follow-up question is how to combine action diffusion with language, map memory, or scene-graph state without losing the real-time edge-control benefit.
