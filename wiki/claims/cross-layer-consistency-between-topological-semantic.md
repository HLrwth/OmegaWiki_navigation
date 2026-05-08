---
title: "Cross-layer consistency between topological and semantic scene graph layers detects navigation failures"
slug: cross-layer-consistency-between-topological-semantic
status: proposed
confidence: 0.45
tags: [scene-graph, topological-map, failure-detection, closed-loop, hierarchical, multi-resolution, embodied-ai]
domain: "Robotics / CV"
source_papers: []
evidence:
  - source: hierarchical-open-vocabulary-3d-scene-graphs
    type: supports
    strength: weak
    detail: "HOV-SG demonstrates that hierarchical SGs with room-level topology and object-level semantics improve language-grounded navigation, suggesting cross-layer alignment carries signal — but the paper does not explicitly test consistency-as-failure-signal."
conditions: "Requires a multi-resolution SG with both a topological waypoint layer and a semantic object layer constructed from the same observation stream. Holds only when both layers are independently grounded (not derived from the same prediction)."
date_proposed: 2026-05-04
date_updated: 2026-05-04
---

## Statement

In a multi-resolution scene graph that contains both a topological waypoint/room layer (encoding reachability) and a semantic object layer (encoding what objects exist where), **disagreement between the two layers is a high-precision signal that the agent is lost or the map is stale**. Specifically: when the object layer's spatial containment predicts the agent is in room X but the topological layer asserts the agent is at a waypoint belonging to room Y, this inconsistency correlates with downstream navigation failure.

## Evidence summary

No paper in the current wiki directly tests this claim. Adjacent evidence:

- [[hierarchical-open-vocabulary-3d-scene-graphs]] (HOV-SG) shows that maintaining a hierarchical SG with room-level topology and object-level semantics improves multi-room language-grounded navigation. This is consistent with the layers carrying complementary information that *could* be cross-checked, but HOV-SG does not test consistency as a failure signal.
- The general principle — that redundant representations enable error detection — is well-established in classical SLAM (loop closure consistency checks) and sensor fusion (Mahalanobis-distance gating).

## Conditions and scope

- Both layers must be grounded *independently* — if the object layer is derived from the same waypoint embedding that defined the topological layer, they are not independent and consistency is trivial.
- Object detection must be reliable enough that detection drift doesn't dominate the disagreement signal (false-alarm rate concern).
- Holds best in indoor multi-room environments where room boundaries are crisp; may degrade in open or corridor-heavy spaces.

## Counter-evidence

- Object detection drift could produce frequent false positives, making the signal too noisy to act on.
- In environments with weak room structure (open offices, outdoor), the room layer is poorly defined and consistency loses meaning.

## Linked ideas

- [[multi-resolution-scene-graph-unifying-topological]] — the construction this claim depends on
- [[closed-loop-fm-sg-reasoning]] — the broader research direction this claim instantiates

## Open questions

- What is the false-alarm rate of cross-layer disagreement under realistic open-vocabulary detection drift?
- How many consecutive frames of disagreement are needed before flagging a failure?
- Does the signal generalize across embodiments (drone vs. ground robot) where room granularity differs?
