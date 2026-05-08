---
title: "ViKiNG: Vision-Based Kilometer-Scale Navigation with Geographic Hints"
slug: "viking-vision-based-kilometer-scale-navigation"
arxiv: "2202.11271"
venue: "RSS"
year: 2022
tags: [topological-map, exploration, latent-goal-model, VIB, geographic-hints, satellite-image, GPS, A-star, physical-search, contrastive-learning, robot-learning]
importance: 4
date_added: 2026-05-05
source_type: tex
s2_id: "95a3456abf114634cffb11621313b045a14fdaf6"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 97
keywords: [ViKiNG, ViKiNG-A*, kilometer-scale navigation, geographic hints, satellite image, roadmap, VIB latent goals, physical A* search, Jackal UGV]
domain: Robotics
code_url: "https://sites.google.com/view/viking-release"
cited_by:
  - vint-foundation-model-visual-navigation
---

## Problem

Long-range visual navigation (km-scale) in previously unseen real-world environments. Pure end-to-end learning struggles to extrapolate beyond training-trajectory length (≤80 m); pure SLAM/geometric reconstruction is brittle to terrain ambiguity (tall grass vs. mud). Humans solve long-range navigation by combining first-person perception with **rough geographic hints** (paper maps, GPS, intuition about where landmarks should be) — but without requiring those hints to be perfectly accurate. How can a learned navigation system use *unreliable* maps as planning hints while keeping low-level control purely image-based?

## Key idea

ViKiNG combines a learned **latent goal model** (RECON-style VIB) for low-level traversability with a learned **goal-directed heuristic** that scores subgoals using overhead maps (satellite or schematic roadmap), and runs both inside a custom A*-like search algorithm called **ViKiNG-A***. Geographic hints serve only as A* heuristics — never as ground-truth localization — so the system stays robust when GPS is noisy or maps are stale. Demonstrates 3 km navigation in unseen environments using a model trained on data from completely different environments with trajectories ≤80 m.

This paper is the **direct prior work** that ViNT (CoRL 2023) builds on for its long-horizon system. ViNT inherits ViKiNG-A* essentially unchanged and replaces the VIB latent subgoal sampler with image-diffusion subgoals.

## Method

### Latent goal model (Section III.A)

Single network predicting four quantities from current observation `o_t` and waypoint `o_w`:
1. Temporal distance `d_t^w`
2. Action `a_t^w`
3. **GPS offset `x_t^w`** (NEW vs. RECON — predicts spatial displacement)
4. Latent waypoint `z_t^w` via VIB encoder (sample from prior `r(z) = N(0, I)` for subgoal proposal)

Trained with VIB objective:
```
L = -E[log q_θ(a, d, x | z, o_t)] + β · KL(p_φ(z|o_w, o_t) || r(z))
```

Like RECON, the VIB prior doubles as a generative model: sample `z ~ r(z)`, decode through `q_θ` to get a *plausible reachable subgoal* with predicted distance, action, and GPS offset.

### Physical A* search — ViKiNG-A* (Section III.B)

This is the algorithm ViNT inherits. Cost function for each candidate waypoint `w` in the open set Ω:

```
f(w) = g(t, w)        ← shortest-path graph cost from current obs to w's parent Pr[w]
     + d_{Pr[w]}^w    ← latent-model predicted distance from parent to w
     + h(w)           ← heuristic toward final goal G (uses geographic hint)
     + v(Pr[w])       ← novelty bonus: visitation-count penalty on the parent
```

The fourth term — visitation-count novelty bonus — **ViNT later drops**. ViKiNG keeps it because diffusion-image subgoals (which are richer) make the bonus less essential.

Each iteration:
1. Pick `w* = argmin_f Ω`
2. Drive to `w*`'s parent through the graph M, then via the policy to `w*` itself
3. Observe new image `o_t`, add to graph
4. Sample new latent waypoints `z ~ r(z)`, decode with current `o_t` to get candidates with positions; add to Ω
5. Re-evaluate cost for all members of Ω (since `o_t` changed)
6. Repeat until close to goal

**Parent pointers** are explicit in this paper: "*We refer to `w_t` as the parent of `w`, and index it as `Pr[w]`. Note that we do not have access to the image `o_w`, as we have not visited the sampled waypoint w yet, and therefore we must store the current image o_t instead.*" — this is the structural reason for the two-distance-term cost function the user encountered when reading ViNT.

### Goal-directed heuristic (Section III.C)

Two heuristic types:

1. **Position-only**: `h(w) = ||x_w - x_G||` — geometric distance to goal in GPS coordinates.
2. **Overhead-image-based**: `h_over(x_w, x_G, x_t, c_t)` learned via **InfoNCE contrastive objective** — predicts probability `p_over(w → G | x_w, x_G, x_t, c_t)` that waypoint `w` lies on a valid path to `G` given current overhead image `c_t`. Heuristic value: `h_over = λ·(1 - p_over)`.

Crucially: training uses *macro-trajectories* — overlapping training trajectories joined by GPS proximity — so `p_over` learns about long-horizon goal structure even though no individual training trajectory exceeds 80 m. This is how ViKiNG generalizes to km-scale goals from short training trajectories.

## Results

- **Reaches goals up to 3 km away** in 10 unseen open-world environments (suburban areas, nature parks, university campus).
- **15× faster than RECON** at exploring novel environments; **25× longer goals** than the longest RECON test.
- **Robust to noisy hints**: works with stale satellite images, occluded roadmaps, and GPS accurate only to 2-5 m (10× the robot's scale — useless for local control).
- **Emergent behaviors**: probes potential paths, backtracks from dead ends — both arising from the A* search structure plus the heuristic, not hardcoded.
- **Schematic roadmaps work as well as satellite images** for the heuristic, demonstrating ViKiNG can use any overhead representation.

## Reading notes

### What `o_w` actually is — and when it exists

Paper line 130 introduces `o_w` directly:
> "At the core of our approach is a deep neural network that takes in the robot's current camera observation **o_t**, as well as **an observation o_w of a potential subgoal w** (we use 'subgoal' and 'waypoint' interchangeably)..."

So `o_w` is an **image observation slot for a potential subgoal**. But — and this is what the paper makes explicit but easy to miss — `o_w` only exists in certain contexts. The model has **two pathways** through it (paper lines 151, 154):

| Pathway | Input | What happens |
|---------|-------|-------------|
| **Encoder pathway** | real waypoint image `o_w` + current obs `o_t` | `p_φ(z\|o_w, o_t)` encodes the pair into latent `z`, then `q_θ({a,d,x}\|z, o_t)` predicts action/distance/GPS-offset |
| **Prior pathway** | nothing about the waypoint — just `o_t` and a sampled `z ~ r(z) = N(0, I)` | `q_θ` decodes `(a, d, x)` *directly* — no `o_w` ever materialized |

Paper line 154 makes this explicit:
> "The latent waypoint representation z_t^w can either be sampled from the prior (which is fixed to r(z)≜N(0, I)), or from the encoder p_φ(z|o_w, o_t) **if a waypoint image o_w is provided**."

So `o_w` is only used when you actually have a real waypoint image. At deployment, that's exactly **three** situations:

1. **Training** — `o_w` is a future-timestep image sampled from the same trajectory as `o_t`. The encoder learns p_φ; the decoder learns q_θ; the KL term forces the encoder to match the prior so prior-pathway sampling later produces feasible latents (paper line 149: "the earlier time step image becomes o_t, and the later image becomes o_w").
2. **Final-goal check** — when testing whether the agent has arrived, `o_G` (the goal image given by the user) is fed in as `o_w`: `q_{θ,φ}({a,d,x} | o_t, o_G)` (paper line 191, the `close(o_t, o_G)` test in Algorithm 1).
3. **Existing graph nodes** — when routing through M to a previously-visited waypoint, that waypoint's stored image plays the role of `o_w`.

For **unvisited subgoals freshly proposed into the open set Ω, `o_w` does not exist**. Paper line 216 spells this out:
> "Note that we **do not have access to the image o_w**, as we have not visited the sampled waypoint w yet, and therefore we must store the current image o_t instead."

This is the structural reason the cost function `f(w) = g(t, w⁻) + d^w_{Pr[w]} + h(w) + v(Pr[w])` has *parent pointers* and a *two-distance decomposition* — there's no `o_w` to query directly, only `o_t` at the parent plus the predicted offset that decoded `(a, d, x)` represents.

### No negative pairs — feasibility comes from the generative model

ViNG's training set has explicit negatives: a synthetic `D_-` of cross-trajectory observation pairs labeled `d = d_max`, teaching T to refuse unreachable queries (see [[ving-learning-open-world-navigation-visual]] Reading notes). ViKiNG drops this entirely — the latent goal model is trained on **positive intra-trajectory pairs only** (paper line 149: "the earlier time step image becomes o_t, and the later image becomes o_w"). No D_-, no d_max sentinel.

This works because ViKiNG reorganizes the operating regime so the model is rarely asked about untraversable pairs in the first place. Three places where "is this reachable?" could come up:

| Where | How ViKiNG handles it |
|---|---|
| **Edges within graph M** | M is built incrementally during deployment from observations the robot just collected — same-trajectory queries, in-distribution for the positives-only-trained model |
| **Subgoal proposals added to Ω** | Latent `z` sampled from the VIB prior `N(0, I)`; the decoder, trained only on positives, produces predictions for *feasible* candidates by construction. Paper line 151 is explicit: "We train the model so that **sampled latent waypoints correspond to feasible locations that the robot can reach from o_t without collision**." |
| **Goal-arrival check** `close(o_t, o_G)` | A true cross-distribution query, handled via threshold on the predicted distance (paper line 222: "checks if the estimated temporal distance d_t^w is less than ε") — not via reachability classification |

The robustness experiment in the paper (line 429) confirms the generative-model-as-implicit-feasibility-filter mechanism: when a new physical obstacle (a parked truck) appears in a previously-mapped path, "the lower-level latent goal model is robust to such obstacles and **only proposes valid subgoal candidates that do not lead to collision**". The VIB prior has implicitly learned the distribution of feasible nearby locations during training; sampling from it cannot produce candidates outside that distribution.

The trade-off: ViNG's approach (explicit D_-) lets you score arbitrary edges in any precomputed graph. ViKiNG's approach (positives-only + generative subgoals + online graph) gives a structurally constrained system that doesn't need negative mining, but requires the graph to be built incrementally during deployment with subgoals coming from the trained generative distribution.

### RECON vs ViKiNG — same VIB, different search regime

ViKiNG inherits RECON's VIB latent-goal-model essentially unchanged at the **encoder/prior/decoder** level. ViKiNG's paper line 159 acknowledges this directly: "An analogous representation has been proposed in prior work [RECON], **but did not predict spatial offsets** and was used only for **uninformed exploration without geographic hints**."

So RECON established the VIB-as-subgoal-proposer recipe; ViKiNG made it **goal-directed**. Three concrete changes:

| Aspect | RECON (CoRL 2021) | ViKiNG (RSS 2022) |
|---|---|---|
| **Decoder output** | `(a, d)` — action + temporal distance | `(a, d, x)` — adds **GPS offset** prediction |
| **Use of prior `r(z)`** | One of three subgoal modes (frontier exploration only — see RECON Sec 4.2) | Sole mechanism for proposing fresh subgoals; used every A* iteration |
| **Search regime** | Uninformed: pick subgoal by visit counts + feasibility (`r(z_t^g) > ε`) — no goal direction | Informed A*: cost `f(w) = g + d_pred + h(w) + v` with heuristic `h` from overhead maps |
| **Side information** | None | Satellite image / schematic roadmap (`c_t`) + goal GPS (`x_G`) |
| **Goal modality** | Image only (`o_g`) | Image + GPS coordinate (`o_G + x_G`) |
| **Per-deployment fine-tuning** | Yes — model is fine-tuned online during exploration | No — zero-shot in new environments |
| **Goal range** | 80 m | 3 km |
| **Time to reach** | ~20 min | ~25 min |
| **Training data** | 18 months teleop random-walk | 42 hours navigation data + odometry + GPS |

#### Why ViKiNG had to add the `x` head

RECON has no `x_t^w` because RECON has no goal-directed heuristic. Without a heuristic, there's no need for absolute positions — RECON only cares about "is this latent feasible from `o_t`?" (yes/no, via `r(z_t^g) > ε`) and "how far?" (via `d`). ViKiNG-A*'s heuristic `h(w, G, c_t)` *requires* the absolute position `x_w` of each candidate to score it against the goal, and the only way to get `x_w` for an unvisited subgoal (no `o_w` yet — see Reading notes above) is to predict it from `(z, o_t)`. Hence the third decoder head.

#### How the prior is used differently

**RECON (paper Sec 4.2 / Algorithm 1)** — three subgoal modes selected by a hand-coded rule:

| Mode | When | Source of subgoal latent |
|---|---|---|
| **Feasible Goal** | `r(z_t^g) > ε` (encoded goal is in-distribution) | encoder applied to actual goal `o_g` |
| **Explore at Frontier** | At least-explored node, low visitation density | `z ~ r(z)` from prior (RECON's exploration step) |
| **Go to Frontier** | Currently far from frontier | encoder applied to least-explored neighbor's image |

**ViKiNG (paper Sec III.B / Algorithm 1)** — every fresh subgoal is sampled from the prior:
> "first sampling z_t^w ~ r(z_t^w) from the prior, and then decoding distances d_t^w, a_t^w, and x_t^w" (line 216)

ViKiNG sees the prior as the *only* mechanism for proposing new candidates; goal-direction comes from the heuristic that scores them. RECON sees the prior as *one of three* mechanisms; goal-direction comes from the rule that decides which mode to invoke.

#### Why this matters for performance

ViKiNG's paper line 115 explicitly attributes its 15× speedup and 25× longer goals to the *informed* part of the search, not to the VIB:
> "In contrast to RECON, which performs an **uninformed** search, ViKiNG incorporates geographic hints... This enables ViKiNG to reach faraway goals, up to 25× further away than the furthest goal reported by RECON, and to reach goals up to 15× faster than RECON when exploring a novel environment."

Same generative subgoal mechanism, dramatically different operating regime. The VIB latent goal model is the *common substrate* between RECON and ViKiNG; the search algorithm and side information are where ViKiNG's contribution lives.

### Comparison to ViNT — fundamentally different subgoal source

This is where ViKiNG and ViNT diverge most clearly. ViNT inherits almost all of ViKiNG's framework (graph M, A*-style cost function, heuristic h, parent pointers) but **replaces the subgoal source**:

| | ViKiNG (RSS 2022) | ViNT (CoRL 2023) |
|---|---|---|
| **Subgoal candidate** is... | a **latent** `z ~ N(0, I)` from the VIB prior | an **image** sampled from a conditional diffusion model `g(s_i \| o_t)` |
| **Image of the subgoal** at sampling time | **None** — there is no o_w until the robot drives there | **Yes** — diffusion hallucinates what the candidate view might look like |
| **Spatial grounding** | predictor `q_θ` decodes `(a, d, x)` directly from `(z, o_t)` | ViNT's distance/action heads ground the hallucinated image against `o_t` (`d(s_i, o_t)`, `a(s_i, o_t)`) |
| **GPS-offset prediction** | yes — `x_t^w` is one of the four predicted outputs | no — ViNT relies on the heuristic `h` for spatial reasoning |
| **Diversity mechanism** | Gaussian prior + VIB regularization | Diffusion's stochastic sampling |
| **Failure mode** | mode collapse — VIB latents may concentrate on a few dominant directions | hallucinated images may be off-distribution but ViNT's heads tend to generalize |
| **Cost-function novelty term `v(Pr[w])`** | yes — visitation-count penalty needed because latent samples cluster | dropped — diffusion samples are diverse enough that this term isn't needed |

### Why ViNT moved away from ViKiNG's latent sampling

ViNT explicitly addresses this design choice in a footnote (ViNT main_arxiv.tex line 221):

> "Prior work has also studied sampling subgoals in a *latent* space [shah2021rapid (RECON)], which may require simpler density models to learn the latent distribution. However, **directly implementing this idea in our framework leads to optimization challenges and poor performance** (see Section sec:exploration-results). Learning a sampling distribution directly in the latent space is an exciting future direction, but orthogonal to the contributions of this work."

ViNT also runs an ablation called **ViNT-R** (the "RECON variant" — line 322 of ViNT) that uses random training-set images as subgoals instead of diffusion samples; this baseline underperforms diffusion. So the empirical case for replacing latent sampling with image-diffusion is reported directly in ViNT.

### Why this matters for the cost function

Re-reading ViKiNG's cost function with `o_w`-presence in mind makes the parent-pointer structure click:

```
f(w) = g(t, w⁻)        ← Dijkstra distance over M from o_t to the parent w⁻ (real graph nodes)
     + d_{Pr[w]}^w     ← q_θ-predicted distance from the parent's o_t to the latent z that defined w
     + h(w)            ← geographic-hint heuristic (uses x_w = x_t + x_t^w)
     + v(Pr[w])        ← novelty bonus on the parent (encourages diversity over latent samples)
```

The first term operates on **observed images** in M; the second term operates **without** an `o_w` — it's a pure (z, o_t) prediction. That's why the robot must first physically route to the parent (where `o_t` matches), then take one short ViNT-driven hop into the imagined latent direction. ViNT's Section 4 cost function has the same structure for the same reason — it inherits this from ViKiNG verbatim.

## Limitations

- **Single embodiment** (Jackal UGV); cross-embodiment transfer not addressed.
- **Image-goal only**; no language goals.
- **VIB latent subgoals** can mode-collapse; ViNT later replaces this with image-space diffusion to improve diversity.
- **Heuristic is per-environment-class**: the contrastive overhead-image heuristic was trained on aerial views similar to test environments; truly novel imagery (e.g., underwater, indoors) would require retraining.
- **Requires GPS** for the geographic hint (even if approximate); pure-vision long-range navigation without any spatial side info is not addressed.

## Open questions

- Can the geographic-hint heuristic be replaced by a foundation-model-derived heuristic (CLIP, satellite-image VLM) without per-environment training? (ViNT 2023 partially answers — uses learned heuristic from same authors but with diffusion subgoals; later work uses CLIP.)
- How does the visitation-count novelty bonus interact with diffusion-based subgoal proposals? (ViNT drops this term; whether that's optimal is not directly tested.)
- Can the latent goal model be made cross-embodiment? (Answered by GNM 2023.)

## My take

ViKiNG is the **structural foundation of ViNT's Section 4** — almost every component the user struggled to understand in ViNT (the parent pointers, the two-distance-term cost function, the heuristic h, the subgoal-sampling-then-physical-search loop) was introduced here. ViNT's contribution is taking ViKiNG's framework and:
1. Replacing VIB latent subgoals → image-space diffusion subgoals (better diversity)
2. Replacing the per-task latent goal model → a foundation-model Transformer (cross-embodiment via GNM data)
3. Dropping the visitation-count novelty term (diffusion samples have built-in diversity)
4. Generalizing across robots

The *physical-search-with-graph + heuristic-from-side-information* idea is ViKiNG's. Reading ViKiNG before ViNT makes ViNT's Section 4 click immediately.

Notable: ViKiNG is also the first paper in this lineage to systematically study **the role of the heuristic** — showing that approximate, noisy maps still yield substantial benefits as A* hints. This is the conceptual bridge between pure-topological-graph methods (SPTM/ViNG/RECON) and modality-flexible navigation foundation models (ViNT/GNM).

## Related

- [[topological-map]]
- [[semi-parametric-topological-memory]]
- [[ving-learning-open-world-navigation-visual]] — earlier paper from same authors; ViKiNG inherits its topological-graph + traversability-network framework
- [[rapid-exploration-open-world-navigation-latent]] — RECON: closest prior work; ViKiNG adds GPS-offset prediction, learned overhead-image heuristic, and physical A* (vs. RECON's uninformed exploration)
- [[vint-foundation-model-visual-navigation]] — ViNT: direct successor; inherits ViKiNG-A* almost unchanged, replaces VIB subgoals with image diffusion

## Claims

- supports: [[topological-memory-without-metric-coordinates-enables]]
