---
title: "Closed-Loop Reasoning: Foundation Models ↔ Scene Graphs"
type: research-opportunity
date_created: 2026-05-02
status: open
research_area: Vision-Language Navigation
tags: []
priority: 3
---

# Closed-Loop Reasoning: Foundation Models ↔ Scene Graphs

## Problem Statement

Current VLN systems treat foundation models (FMs) and scene graphs (SGs) as independent components:

```
┌─────────────────────┐
│  Foundation Model   │  (OmniVLA, GNM, etc.)
│  - Low-level nav    │  Outputs: waypoints, actions, embeddings
└─────────────┬───────┘
              │
              ↓ (one-way: FM observes scene, outputs action)
         [Navigation]
              ↓
         [Scene Graph]  (HOV-SG, ConceptGraphs, etc.)
         - Passive storage
         - No feedback
```

**Problem**: When the FM produces a bad prediction or the SG has stale/incomplete data, there is no mechanism for:
1. The SG to correct the FM's action
2. The FM to query the SG to disambiguate ambiguous decisions
3. Either component to flag errors and trigger replanning
4. The system to learn from failures

**Real-world consequence**:
- FM says "go through that wall" (vision hallucination)
- SG knows "there's a door at (x,y) with relation 'leads_to: kitchen'"
- System collides with wall instead of using SG knowledge
- No recovery mechanism

---

## Closed-Loop Architecture (Proposed)

```
┌──────────────────────────┐
│  Instruction / Goal      │
└────────────┬─────────────┘
             ↓
    ┌────────────────────┐
    │  Scene Graph (SG)  │  (static or dynamic memory)
    │  - Current state   │
    │  - Objects, rooms  │
    │  - Spatial rels    │
    └────────────────────┘
             ↑ ↓
    ┌────────────────────┐
    │  Foundation Model  │  (FM: OmniVLA, GNM)
    │  (Perception Loop) │  - Visual grounding
    │  - Embed image     │  - Action generation
    │  - Predict action  │
    └────────────────────┘
             ↑ ↓
    ┌────────────────────────────┐
    │  Reasoning Loop (NEW)      │  ← Your research
    │  - Ambiguity resolution    │
    │  - Error detection         │
    │  - Graph validation        │
    │  - Recovery strategies     │
    └────────────────────────────┘
             ↑ ↓
         [Execution]
```

**Key interactions**:
1. **Disambiguation**: When FM produces multiple plausible actions, query SG to rank/select
2. **Validation**: After FM outputs action, check against SG for consistency
3. **Error detection**: If action violates SG knowledge, flag and replanning
4. **Recovery**: Use SG as fallback when FM fails
5. **Graph updates**: FM observations can refine/extend SG

---

## Research Opportunities (Open Questions)

### Opportunity 1: Ambiguity Resolution via Scene Graph

**Problem**: Foundation models produce probabilistic outputs. When multiple actions are plausible, which to choose?

**Example scenario**:
```
Instruction: "Go to the couch in the living room"

FM outputs (sorted by confidence):
  1. action=navigate(to: [10.2, 5.1]) [confidence: 0.65]
  2. action=navigate(to: [8.9, 4.8])  [confidence: 0.64]
  3. action=navigate(to: [5.5, 3.2])  [confidence: 0.62]

SG knows:
  - Couch @(10.2, 5.1): red, near_window
  - Couch @(8.9, 4.8):  brown, near_fireplace
  - Couch @(5.5, 3.2):  yellow, near_door

Instruction mentions no color/context.
SG observation: "couch in living room" most consistent with couch @(10.2, 5.1)
  (it's the largest, most central couch)
```

**Research questions**:
- How to encode SG knowledge (object attributes, spatial relations, room context) as constraints for FM action ranking?
- Can you learn a joint scoring function: score(fm_logits, sg_constraints)?
- Does re-ranking close-confidence actions improve success rate?
- Can you quantify: what % of navigation failures are due to ambiguity (N-way choice between plausible actions)?

**Potential approaches**:
- Embed SG object attributes + spatial relations as additional context fed to FM
- Train a lightweight re-ranker: input=(FM top-k actions, SG state) → output=ranked actions
- Use LLM to reason about SG state and rank FM actions
- Graph attention network (GNN) over SG to compute action compatibility scores

**Evaluation**:
- Baseline: FM alone (standard approach)
- Your method: FM + SG disambiguation
- Metric: improvement in success rate, especially on ambiguous instructions

---

### Opportunity 2: FM Output Validation Against Scene Graph

**Problem**: FM can hallucinate or produce physically impossible actions.

**Example failures**:
1. **Wall collision**: FM says "navigate to [0.5, 0.5]" but that's inside a wall (SG knows wall boundary)
2. **Disconnected navigation**: FM tries to navigate to a room on a different floor without using stairs (SG knows multi-level structure)
3. **Object non-existence**: FM says "look at the red book" but SG says no objects of that type exist

**Research questions**:
- How to formally define "FM output is inconsistent with SG"?
- Can you detect invalid actions before execution (predictive validation) vs. after (reactive)?
- What % of FM failures are due to SG-detectable errors?
- How to trade off: action latency (validation adds compute) vs. safety (prevent collisions)?

**Potential approaches**:
- SG as a constraint checker: given FM action, check physical feasibility
  - Is target location within navigable space (not in wall/obstacle)?
  - If multi-floor, is there a path (stairs, elevators)?
  - If instruction mentions object, does it exist in SG?
- Formal verification: encode SG topology as a graph, check FM action against reachability queries
- Monte Carlo simulation: given FM action, simulate trajectory against SG collisions
- LLM reasoning: "Given SG state X and FM action Y, is Y physically valid? Why or why not?"

**Evaluation**:
- Baseline: FM without validation (baseline collision rate)
- Your method: FM + SG validation
- Metrics: 
  - Collision rate reduction
  - False positive rate (blocking valid actions)
  - Latency overhead

---

### Opportunity 3: Error Detection & Failure Attribution

**Problem**: When navigation fails, system doesn't know why or how to recover.

**Related paper**: "Where Did It Go Wrong? Failure Attribution for Embodied Navigation"
- Identifies failure types (perception, planning, execution)
- **Gap**: Does not connect to SG; no recovery strategy

**Example failure cascade**:
```
Step 1: FM outputs "navigate to kitchen"
Step 2: Robot takes 5 steps toward kitchen
Step 3: FM suddenly outputs "stop, blocked"
Step 4: Robot stuck. Why?
  - Perception failure: FM missed an obstacle
  - SG outdated: obstacle not in SG yet
  - FM confidence collapse: ambiguous visual input
  - Execution failure: motor/localization error

Recovery depends on failure type:
  - If perception: update SG with new obstacle
  - If SG outdated: refresh local map
  - If FM uncertain: use SG as fallback
  - If execution: retry or take alternate route
```

**Research questions**:
- Can you classify failures as: FM-error, SG-error, both, neither?
- For each failure type, what is the best recovery strategy?
- Can you predict failures before they happen (e.g., "FM confidence is dropping, prepare SG fallback")?
- How much does closed-loop reasoning reduce failure-to-recovery time?

**Potential approaches**:
- **Failure classifier**: input=(FM outputs, SG state, execution trace) → output=(failure type)
  - Use uncertainty estimation: when FM confidence is low, likely FM-error
  - Compare FM predictions to SG priors: if inconsistent, likely SG-error or outdated
  - Use trajectory divergence: if actual path ≠ predicted path, execution error
- **Recovery strategies per type**:
  - FM-error: fall back to SG-guided navigation (topological waypoints)
  - SG-error: localize + refresh local SG via FM features
  - Both: request human intervention or re-plan from scratch
- **Preventive monitoring**:
  - Track FM confidence over time
  - Monitor SG-FM agreement
  - Trigger recovery before hard failure

**Evaluation**:
- Benchmark: use "Where Did It Go Wrong?" dataset
- Metrics:
  - Classification accuracy (correct failure attribution)
  - Recovery success rate (system recovers vs. gives up)
  - Time-to-recovery (how long to get unstuck)

---

### Opportunity 4: Closed-Loop FM Uncertainty & SG Refinement

**Problem**: FM produces point estimates (single waypoint); SG is static or slowly updated.

**Opportunity**: Use FM uncertainty to guide which parts of SG to refine.

**Example**:
```
FM predicts next action with confidence [0.8, 0.3, 0.2]
- High confidence (0.8): "go to kitchen" — trust FM
- Medium confidence (0.3): "avoid this obstacle" — validate against SG
- Low confidence (0.2): "object identity" — ask SG for help

SG tracks "areas of uncertainty":
- Locations where FM confidence is consistently low
- Objects with contradictory attributes
- Regions not recently observed

Robot prioritizes SG refinement in high-uncertainty areas.
```

**Research questions**:
- How to propagate FM uncertainty through SG?
- Can you learn: which SG regions/objects most need refinement based on FM failures?
- Does active refinement (robot exploring uncertain areas) improve downstream navigation?
- Can you estimate: "I need to refresh this part of the SG to improve navigation by X%"?

**Potential approaches**:
- Uncertainty-weighted SG: attach uncertainty scores to nodes/edges
- Active learning: robot explores highest-uncertainty regions to refine SG
- Bayesian graph updates: incrementally update SG node beliefs based on FM observations
- Predictive refinement: predict where FM will fail, refine SG there first

**Evaluation**:
- Baseline: static SG
- Your method: active refinement guided by FM uncertainty
- Metrics:
  - Success rate improvement over time
  - SG accuracy in refined regions
  - Computational cost of refinement

---

### Opportunity 5: Multi-Modal Error Handling (FM + SG failures together)

**Problem**: What if both FM and SG are wrong?

**Example**:
```
True world: Hallway ends at a brick wall with a hidden door (camouflaged).

FM sees: Hallway continues (hallucination)
SG knows: Hallway should end (but door is not marked in SG)

Result: FM navigates into wall. SG validation fails (but SG also doesn't know about the door).
```

**Research questions**:
- Can you detect when FM and SG agree but both are wrong?
- What signals indicate "surprising discrepancy" that requires human annotation or exploration?
- How to recover gracefully when both components fail?
- When is it safe to override SG with FM (FM knows more recent observations)?

**Potential approaches**:
- Consensus scoring: only trust actions where FM and SG strongly agree
- Anomaly detection: flag states where both produce unusual outputs
- Graceful degradation: fallback to pure reactive navigation when both fail
- Human-in-the-loop: ask human for clarification in ambiguous cases

**Evaluation**:
- Create adversarial scenarios where both FM and SG are wrong
- Metrics:
  - Detection rate (how often system notices something is wrong)
  - Recovery rate (graceful vs. hard failure)
  - Precision (false alarms vs. true anomalies)

---

## Connections to Field's Open Questions

Your research directly addresses:

| Field Open Question | Your Opportunity | Link |
|---|---|---|
| "Can foundation models handle ambiguous instructions?" | Opportunity 1 (disambiguation) | SG resolves ambiguity |
| "How to detect and recover from navigation failures?" | Opportunity 3 (error attribution) | Classify failures, enable recovery |
| "How to build real-time scene graphs?" | Opportunity 4 (uncertainty-guided refinement) | Focus on high-uncertainty regions |
| "Can VLMs + scene graphs work together?" | All opportunities | Direct integration of FM and SG |
| "How to handle dynamic environments?" | Opportunity 4 + 5 | Active refinement + anomaly detection |

---

## Research Design Sketch

### Phase 1: Disambiguation (Opportunity 1)
**Goal**: Show that SG knowledge can improve FM action selection.

**Scope**:
- Use existing OmniVLA or GNM as FM
- Use existing ConceptGraphs or HOV-SG as SG
- Implement SG-based re-ranker for FM top-k actions
- Evaluate on R2R-Val or REVERIE with ambiguous instructions

**Deliverable**: "Disambiguating Foundation Model Navigation via Scene Graph Constraints"

---

### Phase 2: Validation + Recovery (Opportunities 2 + 3)
**Goal**: Detect FM/SG errors and trigger recovery.

**Scope**:
- Build failure classifier (FM-error vs. SG-error)
- Implement recovery strategies per failure type
- Evaluate on trajectory segments with induced failures (FM hallucinations, stale SG)

**Deliverable**: "Robust Closed-Loop Navigation: Error Detection and Recovery via FM-SG Reasoning"

---

### Phase 3: Active Refinement (Opportunity 4)
**Goal**: Use FM uncertainty to guide which parts of SG to refine.

**Scope**:
- Track FM uncertainty over navigation trajectory
- Identify regions where SG needs updating
- Allocate robot exploration budget to high-value refinement
- Show improvement in downstream navigation

**Deliverable**: "Uncertainty-Driven Scene Graph Refinement for Long-Horizon Navigation"

---

### Phase 4: Error Handling (Opportunity 5)
**Goal**: Graceful degradation when both FM and SG fail.

**Scope**:
- Create test cases where both are wrong
- Implement consensus + anomaly detection
- Show graceful failure vs. hard crash

**Deliverable**: "When Both Models Fail: Anomaly Detection and Recovery in Closed-Loop Navigation"

---

## Why This Direction is Novel & Impactful

### Novel
1. **No existing work** explicitly studies closed-loop FM ↔ SG reasoning
2. **Integration point is unexplored**: papers use FM and SG independently
3. **Error handling is under-explored**: most VLN papers don't address failure recovery
4. **Addresses field's key bottleneck**: failure recovery is in open questions everywhere

### Impactful
1. **Directly solves convergence problem**: As field adopts FM + SG combo, closed-loop reasoning becomes essential
2. **Multi-method relevance**: insights apply to any FM (ViNT, GNM, OmniVLA) + any SG (ConceptGraphs, HOV-SG, Dynamic SG)
3. **Real-world deployment value**: failure recovery is the difference between research demo and deployed system
4. **Opens new research thread**: once you establish closed-loop reasoning, follow-ups can optimize each component

---

## Benchmark / Evaluation Strategy

### Datasets / Benchmarks to Use
- **R2R** (Room-to-Room): standard VLN benchmark, test disambiguation
- **REVERIE**: more complex instructions requiring reasoning
- **Your own dataset**: synthetic failure cases (FM hallucinations, stale SG, multi-error scenarios)

### Metrics
1. **Success Rate (SR)**: task completion
2. **Path Length Weighted Success (PLWS)**: efficiency
3. **Error Localization Accuracy**: can you correctly identify failure type?
4. **Recovery Rate**: what % of failures can you recover from?
5. **Failure Overhead**: validation latency (how much slower is closed-loop reasoning?)

### Baselines
- FM alone (OmniVLA without SG feedback)
- SG alone (topological navigation, no FM)
- FM + SG (current approach: independent components)
- Your closed-loop FM ↔ SG reasoning

---

## Related Work to Build On

**Key papers already in your wiki**:
- ConceptGraphs (scene graph representation)
- HOV-SG (hierarchical scene graphs)
- NavGPT (LLM reasoning for VLN)
- MC-GPT (topological maps + reasoning)
- "Where Did It Go Wrong" (failure attribution)
- OmniVLA, GNM (foundation models for navigation)

**Connections**:
- Your work = ConceptGraphs (structure) + GNM (low-level) + NavGPT (reasoning) + "Where Did It Go Wrong" (recovery)

---

## First Steps

1. **Pick ONE opportunity** to start (suggest: Opportunity 1 or 3, most concrete)
2. **Implement proof-of-concept**: show that closed-loop reasoning helps on a small set of test cases
3. **Write it up as a workshop paper** to get early feedback
4. **Then scale to full benchmark evaluation**

---

## Unanswered Fundamental Questions

These will drive your research:

1. **How much do FM and SG disagree in practice?**
   - Run OmniVLA on real scenes, build SG with ConceptGraphs
   - Measure: % of FM actions inconsistent with SG
   - If disagreement is rare (<5%), closed-loop reasoning is less urgent
   - If high (>30%), it's a critical problem

2. **What's the computational budget for closed-loop reasoning?**
   - FM inference: ~100ms
   - SG query: ~10ms
   - Reasoning (re-ranking, validation): ? ms
   - Is closed-loop feasible at robot control rates (10–30 Hz)?

3. **Can you learn a single joint model instead of reasoning loop?**
   - Train end-to-end FM that's already aware of SG structure
   - vs. your approach: add explicit reasoning layer on top
   - Both are valid; your approach is more interpretable, modular

4. **How much does SG quality matter?**
   - Test with perfect SG, noisy SG, outdated SG
   - At what SG quality threshold does closed-loop reasoning break?

---

## Potential Challenges & Mitigations

| Challenge | Mitigation |
|-----------|-----------|
| SG construction is slow (bottleneck) | Don't solve this; assume SG is given. Focus on reasoning. |
| FM sometimes better than SG (recent observations) | Detect and allow FM override when confidence is very high |
| Adds latency to navigation loop | Quantify overhead; show it's worth it for success rate gain |
| Hard to ground language in SG structure | Use open-vocabulary features (CLIP embeddings) as common representation |
| Testing in simulation only (not real robots) | Start with sim; identify key results to validate on real robots later |

---

## Linked Ideas

- [[multi-resolution-scene-graph-unifying-topological]] — concrete instantiation: unify topological and semantic scene graph layers, use cross-layer consistency as the failure-detection signal that this direction calls for
- [[goal-aware-unified-subgoal-proposal-beyond]] — concrete instantiation: replace ViNT/ViKiNG's goal-agnostic random subgoal sampler with a goal-aware unified proposer that exploits structural understanding (doors, junctions) at proposal time, not just at scoring time
