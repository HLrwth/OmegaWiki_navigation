---
title: "Multi-Resolution Scene Graph Unifying Topological and Semantic Layers"
slug: multi-resolution-scene-graph-unifying-topological
status: proposed
origin: "conversation 2026-05-04 — observation that topological graphs and 3D scene graphs are complementary and the room/region layer of hierarchical SGs already implicitly contains a topological graph"
origin_gaps:
  - cross-layer-consistency-between-topological-semantic
tags: [scene-graph, topological-map, hierarchical, multi-resolution, closed-loop, failure-detection, embodied-ai]
domain: "Robotics / CV"
priority: 4
pilot_result: ""
failure_reason: ""
linked_experiments: []
date_proposed: 2026-05-04
date_resolved: ""
---

## Motivation

Current navigation systems treat topological graphs and 3D scene graphs as separate representations. But the room/region layer of hierarchical scene graphs ([[hierarchical-open-vocabulary-3d-scene-graphs]], [[sayplan-grounding-large-language-models-using]]) already implicitly *is* a topological graph. The two structures should be unified, with cross-layer consistency exploited as a failure-detection signal — directly operationalizing the [[closed-loop-fm-sg-reasoning]] direction.

The pure-topological lineage ([[semi-parametric-topological-memory-navigation]] → [[gnm-general-navigation-model-drive-any]] → [[vint-foundation-model-visual-navigation]] → [[embodied-navigation-foundation-model]]) and the pure scene-graph lineage ([[conceptgraphs-open-vocabulary-3d-scene-graphs]] → [[sg-nav-online-3d-scene-graph]]) optimize for different things. A unified multi-resolution representation would inherit both strengths.

## Hypothesis

A multi-resolution scene graph with the structure:

```
floor          (1 node)
  └─ rooms             (coarse topological graph — multi-room routing)
       └─ keyframe waypoints   (fine topological graph — sub-room routing)
            └─ objects         (semantic queries, language grounding)
```

will outperform both pure-topological and pure-scene-graph baselines on long-horizon VLN benchmarks (RxR, R2R-Long), AND inconsistency between layers (e.g., object-layer evidence contradicting waypoint-layer reachability) will be a high-precision failure signal usable without ground-truth feedback.

## Approach sketch

1. **Construction**: extend HOV-SG-style hierarchical SG with a fine waypoint layer below rooms. Waypoint nodes are SPTM-style keyframe embeddings; edges are learned reachability (frozen DINOv2 features + cosine similarity to avoid environment-specific training).
2. **Cross-layer consistency check**: for each waypoint, the object layer predicts which room it belongs to via spatial containment. The room layer independently asserts which room the agent is in. Disagreement → flag as potentially lost.
3. **Closed-loop reasoning**: when a flag fires, the foundation model is invoked to disambiguate by querying the SG ("what objects do you see vs. what I expected at this waypoint?").
4. **Evaluation**: success rate, SPL on RxR/R2R-Long; precision/recall of failure detection vs. ground-truth episode failures; latency vs. pure-SG and pure-topological baselines.

## Expected outcome

- 5–10 pp SPL improvement over pure scene-graph baselines on long-horizon VLN due to better routing.
- 5–10 pp SR improvement over pure-topological baselines on object-grounded tasks (REVERIE, ObjectNav) due to semantic queries.
- Failure-detection precision >0.7 on lost-trajectory episodes — useful for triggering recovery without ground truth.

## Risks

- **Construction overhead**: adding the waypoint layer to an already heavy scene-graph pipeline may push latency above the ~5 Hz navigation speed bar. Mitigation: lazy waypoint-layer construction, only when entering a new room.
- **Cross-layer disagreement may be noise, not failure**: object detection drift is itself unreliable, so disagreement might trigger false alarms. Mitigation: require multiple frames of disagreement before flagging.
- **HOV-SG / Hydra already do most of this**: novelty depends on whether the cross-layer-consistency failure signal is genuinely new (likely yes; not in current wiki).

## Pilot results

(none yet)

## Lessons learned

(none yet)
