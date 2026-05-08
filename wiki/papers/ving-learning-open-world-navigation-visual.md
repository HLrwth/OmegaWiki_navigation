---
title: "ViNG: Learning Open-World Navigation with Visual Goals"
slug: "ving-learning-open-world-navigation-visual"
arxiv: "2012.09812"
venue: "ICRA"
year: 2021
tags: [topological-map, image-goal-navigation, semi-parametric, traversability, offline-learning, dynamical-distance, open-world, robot-learning]
importance: 4
date_added: 2026-05-05
source_type: tex
s2_id: "0fd47bf484a05001ce787747cf5a879b9202ebfa"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 127
keywords: [ViNG, visual navigation, topological graph, traversability, dynamical distance, negative mining, graph pruning, Jackal UGV]
domain: Robotics
code_url: "https://sites.google.com/view/ving-robot"
cited_by:
  - rapid-exploration-open-world-navigation-latent
  - viking-vision-based-kilometer-scale-navigation
---

## Problem

Goal-conditioned visual navigation in real outdoor environments. Prior topological-graph methods (SPTM, SoRB) work in simulation but break on real-world video due to (a) distribution shift between training-time intra-trajectory pairs and deployment-time cross-trajectory pairs, and (b) graph density blowing up as observations accumulate. Pure RL methods need online interaction or simulators, which are infeasible for outdoor robots.

## Key idea

ViNG learns goal-conditioned visual navigation **purely from offline data** by combining a learned dynamical-distance function with a topological graph and a separate relative-pose controller. Three engineering insights make this work where prior methods fail:

1. **Negative mining** — augment training pairs with cross-trajectory observation pairs labeled with maximum distance `d_max`. Without this, the distance function generalizes poorly to graph-time queries.
2. **Graph pruning** — sparsify the topological graph by dropping near-zero-distance edges (T(o_i, o_j) < δ_sparsify). Prevents quadratic graph growth.
3. **Decoupled controller** — instead of policy distillation, learn a separate relative-pose predictor P(o_i, o_j) that outputs (Δx, Δy); a PD controller drives the robot. Cleaner gradients, more reliable than end-to-end policies.

Demonstrated on a Clearpath Jackal in real outdoor environments with last-mile delivery and warehouse inspection use cases.

## Method

### Two learned functions (Section IV.A, IV.C)

- **Traversability function T(o_i, o_j) ∈ ℝ⁺**: predicts the number of timesteps a behavior policy would take to navigate between two observations. Trained as a 50-class classifier (cross-entropy loss over discretized timesteps, max 50). Architecture: shared MobileNet encoder + 3 dense layers.
- **Relative pose predictor P(o_i, o_j) → (Δx, Δy)**: trained on intra-trajectory pairs with odometry as supervision (ℓ₂ regression).

Both share the MobileNet encoder for efficiency.

### Negative mining (Key Idea 1, Section IV.A.1)

Training data:
```
D_+ = {(o_i, o_j, d = min(j-i, d_max))}    intra-trajectory pairs
D_- = {(o_i, o_j, d = d_max)}              cross-trajectory pairs (different episodes)
```

Without `D_-`, T overestimates distance for unfamiliar but similar-looking pairs at deployment, and the graph becomes either too dense or unable to localize cross-trajectory observations. The cross-trajectory negatives cure this distribution shift — the paper reports it as critical to real-world performance.

### Graph pruning (Key Idea 2, Section IV.B.1)

The graph M = (nodes = observations, edges weighted by T) would grow O(N²) without pruning. ViNG drops edges with `T < δ_sparsify` (very-easy traversals — the controller handles them implicitly) and keeps only meaningful edges. This is the actionable part of "topological abstraction" — graph density tied to traversal difficulty.

### Deployment loop (Algorithm 2)

```
input: current obs o_t, goal obs o_G, graph M
1. Localize o_t and o_G in M using T (most-traversable neighbor)
2. P_path ← Dijkstra(M, o_t, o_G)        ← shortest path
3. Δp ← P(o_t, o_w1)                      ← relative pose to next waypoint
4. u_t ← PD-Controller(Δp)
return u_t
```

Each timestep re-localizes and replans — fully closed-loop. The controller is a vanilla PD on the predicted relative pose.

## Results

- **Outperforms prior topological-graph methods** (SPTM, SoRB) and end-to-end RL on real outdoor goal-reaching, especially long-horizon tasks (>50 m).
- **Generalization to unseen environments**: succeeds in test environments not seen during training; on-the-fly adaptation by adding new observations to the graph.
- **Ablations confirm both key ideas**: removing negative mining or graph pruning each cause clear performance drops.
- **Real-world demos**: last-mile package delivery and warehouse inspection on a Jackal UGV.

## Reading notes

### Terminology: T has three names

The paper uses **"traversability function"**, **"(learned) distance function"**, and **"dynamical distance"** interchangeably for T (paper lines 99 / 181 / 211 / 212 / 230 / 269). They differ only in framing — *traversability* asks "can the controller make this transition?", *distance* asks "how many timesteps?". Equivalent because 0 timesteps = trivially reachable, d_max timesteps = unreachable / off-trajectory.

### Distance unit is behavior-policy timesteps (not seconds, not meters)

T predicts **the number of timesteps the data-collection policy actually took** between two observations (line 212), discretized into 50 bins for cross-entropy. This is *not* shortest-path distance — the paper acknowledges (line 212) that supervised learning on `j − i` may overestimate optimal-controller distance. TD-learning is mentioned as an alternative but yielded negligible gains. At ~4 Hz typical for this lineage, d_max = 50 ≈ 12.5 s, roughly 6 m horizon for a 0.5 m/s Jackal.

### Labels are 100% self-supervised — no human annotation

- **D_+ label**: just the trajectory time-index difference `d = min(j − i, d_max)`. Free from the data structure — trajectories are recorded as `(o_1, a_1, o_2, a_2, ...)`, so the label is built in.
- **D_- label**: fixed constant `d = d_max` for any cross-trajectory pair. This is a *synthetic regularization label*, not a measured distance. Without it, T sees only "small d, same trajectory" pairs at training but is queried on cross-trajectory pairs at graph-build time, causing distribution-shift collapse (line 223).
- **P label**: relative pose `(Δx, Δy)` from onboard odometry on intra-trajectory pairs (line 259).

The 40-hour training set is reused from **BadGR** (Kahn et al. 2020), itself collected by a self-supervised data-collection policy. So the entire pipeline — data collection, T labels, P labels — is human-out-of-the-loop. The labels for T are particularly elegant: index arithmetic on already-recorded trajectories.

### Algorithm 1 line 7 is misleading — P is trained on D_+ only

Algorithm 1 line 7 (line 203) reads `P ← UpdateRelativePoseFn(P; B_+ ∪ B_-)`, but Implementation Details (line 272) says explicitly:
> "The relative pose predictor P is trained on **D_+** to minimize the ℓ₂ regression loss."

The prose is correct: D_- has no valid `(Δx, Δy)` label (cross-trajectory observations have no measurable pose offset), so it cannot supervise P. Algorithm 1 line 6 confirms this implicitly — the pose label `p_ij` is added to D_+ only. The pseudocode appears to have an oversight.

### Why D_- is needed here but not in ViKiNG/ViNT

The negative-mining trick is specific to ViNG's operating regime: **the graph M is built once, offline, from the full 40-hour multi-trajectory BadGR dataset.** Edges in M therefore include cross-trajectory pairs `(o_i^(k), o_j^(ℓ))` with `k ≠ ℓ` — same-place-different-day, different-weather, different-route. Without D_-, T trained only on intra-trajectory positives would output some arbitrary small distance for these pairs at graph-build time, and the topological graph would either become uselessly dense or place spurious edges between unreachable locations (paper line 223). The d_max sentinel teaches T to refuse these queries.

The successor papers structurally avoid this:

- [[viking-vision-based-kilometer-scale-navigation]] (ViKiNG) and [[vint-foundation-model-visual-navigation]] (ViNT) both build M **incrementally during deployment**, populated only by observations from the current trajectory. So edge-scoring queries within M stay in-distribution (same-trajectory) and the model needs no negative training.
- For *new* subgoals (where ViNG would face cross-trajectory queries), ViKiNG samples from the VIB prior and ViNT samples from a conditional diffusion model. Both generators are trained only on positive pairs, so by construction they produce *feasible* candidates — there's no "is this reachable?" question to answer.
- The only place the successors face a true cross-distribution query is the goal-arrival check `close(o_t, o_G)`, which they handle with a simple distance threshold, not a reachability classifier.

ViNG needed D_- because it had to score arbitrary edges in a precomputed graph. ViKiNG and ViNT shifted the regime so this query class never arises. This is one of the under-emphasized architectural shifts in the lineage — a different way to organize the topological-graph pipeline that obviates negative mining entirely.

### No active exploration — graph must be pre-built

ViNG's deployment loop has no "discover new region" branch. Goal images must lie within the pre-built graph M, otherwise `AssociateToVertex` fails. Two operating modes:

- **In-domain (Sec. V.A)**: graph built offline from the 40-hour BadGR dataset; goals must be in the pre-explored area.
- **Generalization (Sec. V.B)**: a *human teleoperates* the robot for a few dozen minutes to seed coverage in a new environment, then ViNG self-replays by sampling random *previously-seen* images as goals (line 332). This is not true exploration — the robot never proposes goals it hasn't already observed; it just refines T and P on already-covered ground.

True autonomous exploration into unobserved regions only appears in [[rapid-exploration-open-world-navigation-latent]] (RECON), which adds the **"Explore at Frontier"** branch — sampling a fresh latent `z ~ r(z)` from the VIB prior and decoding into a plausible-but-unseen subgoal. ViNG cannot do this; the VIB prior doesn't exist yet in this paper.

This is the structural gap that motivates the next paper in the lineage.

## Limitations

- **Requires reasonable visual coverage** of the deployment environment in M; cannot navigate to truly unobserved regions (no exploration mechanism — that comes in RECON).
- **Single embodiment** — outdoor wheeled robot only.
- **No language goals** — image-goal only.
- **Discretized timestep classification** is coarse; the paper acknowledges TD-learning could improve this but reports negligible gains in their experiments.
- **Static graph at deployment**: the graph M is fixed after data collection; doesn't grow during navigation.

## Open questions

- Can graph pruning thresholds be learned rather than hand-tuned?
- How to extend ViNG to environments where the offline data does not cover the full goal region? (Answered by RECON 2021 — VIB-based exploration extends ViNG's topological-graph framework to discover new regions.)

## My take

ViNG is the **immediate predecessor of RECON** and a practical ancestor of both GNM and ViNT. Its three key engineering insights — negative mining, graph pruning, decoupled traversability + pose predictor — are the practical foundations on which the entire Levine-lab navigation foundation-model lineage stands. RECON adds a VIB latent-goal sampler for exploration; GNM scales the image-goal distance/policy recipe across robot embodiments; ViNT then scales GNM with a Transformer and adds image-diffusion subgoals. But the basic *graph-with-learned-distance + Dijkstra + relative-pose-controller* recipe is ViNG's. Reading SPTM (2018) → ViNG (2020) → RECON (2021) → ViKiNG (2022) → GNM (2023) → ViNT (2023) gives a clean structural progression of one research line.

Notable: ViNG explicitly emphasizes that the graph nodes are **not associated with world coordinates** (Fig. 1 caption — "the top-down satellite image is provided only for visualization and is not available to our method"). This is the cleanest statement of the "connectivity-not-coordinates" topological-graph philosophy in the lineage.

## Related

- [[topological-map]] — ViNG is a canonical real-world example
- [[semi-parametric-topological-memory]] — ViNG is a learned-distance + offline-data variant
- [[rapid-exploration-open-world-navigation-latent]] — direct successor; RECON adds VIB latent-goal sampling for exploration on top of ViNG's framework
- [[gnm-general-navigation-model-drive-any]] — later cross-embodiment scaling of the ViNG-style image-goal policy + temporal-distance graph recipe
- [[semi-parametric-topological-memory-navigation]] — SPTM is the conceptual predecessor that ViNG operationalizes for real outdoor deployment

## Claims

- supports: [[topological-memory-without-metric-coordinates-enables]]
