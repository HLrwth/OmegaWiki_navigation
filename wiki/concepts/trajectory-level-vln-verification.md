---
slug: trajectory-level-vln-verification
name: "Trajectory-Level VLN Verification"
aliases: [look-backward verification, trajectory audit, VLN self-audit]
maturity: emerging
part_of:
  - long-horizon-vln
key_papers:
  - three-step-nav-hierarchical-global-local
tags: [vln-ce, mllm, verification, backtracking]
---

## Overview

Trajectory-level VLN verification checks whether the route executed so far satisfies completed instruction segments before the agent advances or stops. It complements local visual grounding with a global audit of visited viewpoints, landmarks, and movement history.

## Why it matters

MLLM navigators can make locally plausible choices while gradually drifting away from the intended route. A trajectory audit provides a chance to catch accumulated error, backtrack, look around, or delay advancing to the next sub-goal.

## Key paper

- [[three-step-nav-hierarchical-global-local]]: uses a look-forward/look-now/look-backward protocol and an adaptive judge with stay, continue, backtrack, and look-around meta-skills.

## Open questions

Verification quality depends on the MLLM's ability to interpret visual history and instruction progress. The next challenge is making this reliable under noisy real-robot observations and long execution horizons.
