---
title: "Goal-aware unified subgoal proposal — beyond random sampling in physical-search navigation"
slug: goal-aware-unified-subgoal-proposal-beyond
status: open
origin: "conversation 2026-05-05 — observation that ViNT's diffusion sampler and ViKiNG's VIB prior generate subgoal candidates without any goal-directed semantic structure, so the optimal subgoal (e.g., a doorway when leaving a room) is unlikely to appear among K random samples"
origin_gaps:
  - random-subgoal-sampling-inefficient-structured-environments
tags: [scene-graph, topological-map, foundation-model, subgoal-proposal, closed-loop, navigation, embodied-ai]
domain: "Robotics / CV"
priority: 4
pilot_result: ""
failure_reason: ""
linked_experiments: []
date_proposed: 2026-05-05
date_resolved: ""
---

## Motivation

ViKiNG-A* and ViNT's Section 4 follow a **propose-then-score** pattern: a generative model (VIB prior in [[viking-vision-based-kilometer-scale-navigation]] / image-space diffusion in [[vint-foundation-model-visual-navigation]]) emits K random subgoal candidates, and a heuristic h scores them against the long-horizon goal. The heuristic is the only place where goal information enters; the sampler is goal-agnostic.

This factorization is clean but exposes a real bottleneck: **the optimal subgoal cannot be selected if it isn't proposed.** Concrete failure mode — robot is in a closed room with a single door; the optimal subgoal is "the doorway." Diffusion / VIB samplers, trained to cover plausible-from-o_t views, produce K diverse candidates of arbitrary in-room views. With small K, the door is unlikely to appear; with large K, the system pays compute and memory for redundancy. Either way, structural affordances that humans would target first (doors, junctions, exits) get no special treatment.

## Hypothesis (high-level — concrete architecture TBD)

A navigation system that **integrates structural / semantic understanding into the subgoal proposer itself** — rather than only into the heuristic that scores random candidates — will be substantially more sample-efficient on long-horizon, structurally-rich environments (multi-room indoor VLN, building-scale ObjectNav, semantic outdoor goals).

The interesting design question is **how** to integrate this. The naive answer — run two parallel proposers (diffusion + scene-graph affordance detector) and union their outputs — is unsatisfying:

- adds a second model to the inference path → latency and compute cost
- two distinct training pipelines → harder to scale
- the "fusion" point is downstream of two independent generators → no joint optimization

A more elegant solution would be **unified and closed-loop**: a single representation that the foundation model uses for both perception and planning, where the act of proposing the next subgoal is informed by structural understanding *without* needing a separate detector. Possibilities (none yet developed):

1. **SG-conditioned diffusion**: condition the subgoal generator on a hierarchical scene graph (rooms, doors, junctions); door-aware proposals fall out of the conditioning rather than from a parallel module.
2. **Affordance-tokenized foundation model**: extend the FM's input vocabulary to include "exit", "door", "junction" tokens detected online, so the policy itself attends to structural elements.
3. **Goal-conditioned latent sampling**: replace the unconditional VIB prior with a posterior conditioned on the long-horizon goal `G` and the current scene graph state — `q(z | o_t, G, SG)` — so sampled subgoals are *already* goal-aware at proposal time.
4. **Iterative closed-loop refinement**: propose K candidates, query the FM/SG for which structural features are missing, propose a refined K conditioned on that feedback.

These are sketches, not commitments. The unifying theme: **break the rigid propose-then-score factorization and let goal information flow into proposal.**

## Risks / what to test first

- **Naive hybrid baseline must lose.** If two-proposer (diffusion + SG-affordance) already wins on sample-efficiency, that's a useful result but not the unified vision; it says the architectural problem can be patched without redesign.
- **Bottleneck location is unverified**. The hypothesis assumes the proposer is the bottleneck, not the heuristic. A controlled study on ViNT/ViKiNG with K = 8, 16, 32, 64 on multi-room benchmarks would test this directly: if performance plateaus at small K, the heuristic (not proposer) is the limit and this idea is misframed.
- **SG construction at navigation speed remains hard.** ConceptGraphs and HOV-SG run at ~0.5 Hz; ViNT runs at 4 Hz. Any integrated approach must either (a) run a lighter SG, (b) accept a 8× slowdown, or (c) update the SG less frequently than the policy.
- **Generative-model conditioning on SG is non-trivial.** Conditioning a diffusion model on graph-structured input is open research.

## Connection to existing wiki ideas

- [[closed-loop-fm-sg-reasoning]] — the umbrella direction; this idea is the "structural subgoal proposal" instantiation
- [[multi-resolution-scene-graph-unifying-topological]] — the SG construction this idea would query at proposal time; the room/door/object hierarchy is exactly the structural input the proposer needs
- [[cross-layer-consistency-between-topological-semantic]] — sibling claim about consistency-as-failure-signal; this idea uses cross-layer richness for proposal, not just for failure detection

## Pilot results

(none yet — direction not yet operationalized)

## Lessons learned

(none yet — to be filled after first experiment)
