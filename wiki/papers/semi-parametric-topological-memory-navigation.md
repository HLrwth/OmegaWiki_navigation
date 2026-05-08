---
title: "Semi-parametric Topological Memory for Navigation"
slug: semi-parametric-topological-memory-navigation
arxiv: "1803.00653"
venue: "ICLR"
year: 2018
tags: [topological-map, memory, graph-navigation, image-goal-navigation, embodied-ai, semi-parametric, reachability, unseen-environments]
importance: 4
date_added: 2026-05-04
source_type: pdf
s2_id: "c0d96d1ea69855a5a3abf614f17095c29b3339a4"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 423
keywords: [topological memory, semi-parametric, reachability network, navigation graph, unseen environments, image-goal navigation]
domain: "Robotics / CV"
code_url: ""
cited_by:
  - ving-learning-open-world-navigation-visual
  - rapid-exploration-open-world-navigation-latent
  - lm-nav-robotic-navigation-large-pre
  - vint-foundation-model-visual-navigation
  - gnm-general-navigation-model-drive-any
---

## Problem

An agent must navigate to a goal location in a previously **unseen** environment. Prior parametric approaches (end-to-end RL, metric maps) either require extensive training in each environment or struggle to generalize. How can an agent rapidly build a useful spatial memory from short exploration footage and use it to plan goal-directed paths?

## Key idea

**Semi-parametric topological memory (SPTM)** splits the memory architecture into two complementary parts:

1. **Non-parametric part** — a graph G = (N, E) where nodes are recorded observation frames and edges encode *reachability* (not metric distance). No coordinate system is needed.
2. **Parametric part** — a deep retrieval network R(o_1, o_2) that classifies whether two observations are *temporally close* (within ΔT timesteps along a trajectory). Implemented as a Siamese encoder + 2-way softmax; the close-class probability is used as a continuous similarity score at deployment.

The key insight is that topological connectivity is sufficient for planning: you do not need to know *where* locations are in metric space, only *which pairs are reachable* and in what order to traverse them.

## Method

### Graph construction (exploration phase)
Given ~5 minutes of random-walk footage in the target environment:
1. Sample keyframes at regular intervals as graph nodes.
2. For each pair of nearby frames, query R to decide whether to add an edge.
3. The result is a sparse topological graph of the environment.

### Localization
At navigation time, match the current observation o to the closest graph node by finding argmax_n R(o, n_i) over all nodes.

### Planning
Run Dijkstra's shortest path on the topological graph from the current localized node to the node closest to the goal image.

### Retrieval network R (Section 3.1)
- **Architecture**: Siamese — each observation encoded by a ResNet-18 to a 512-d embedding; the two embeddings are concatenated and passed through a 5-layer fully-connected network ending in a **2-way softmax** (close vs. far).
- **Loss**: cross-entropy. Output is a binary classifier, not a continuous reachability regressor.
- **Labels (auto-generated from trajectory timestamps)**:
  - Positive (y = 1): `|i − j| ≤ ΔT = 20` timesteps
  - Negative (y = 0): `|i − j| ≥ M · ΔT = 5 · 20 = 100` timesteps
  - Pairs in the gap (`20 < |i − j| < 100`) are *not used* — this margin prevents ambiguous mid-distance pairs from polluting the binary signal.
- **Data source**: random-walk trajectories collected by a random agent (no expert demos). Trained once across many training environments; deployed unchanged in unseen test environments.

## Results

- Evaluated in 3D maze environments (Labyrinth); goal-directed navigation with novel start/goal configurations.
- SPTM success rate **3× higher** than best baseline.
- Works with only 5 minutes of exploration footage per unseen environment.
- Ablations show both the graph structure and the reachability network are necessary.

## Reading notes

### R is a binary classifier, not a continuous reachability score

The wiki page previously said `R(o_1, o_2) → [0,1]` — that's loose. The actual architecture (paper line 174–177):
> "We use a **siamese architecture**... ResNet-18 → 512-d embeddings → concatenated → 5-layer FC → **2-way softmax**. The network is **trained in supervised fashion with the cross-entropy loss**."

So R is a 2-way classifier over {close, far}. The probability of the "close" class is used as a continuous similarity at deployment (for nearest-neighbor localization, shortcut-edge thresholding, and waypoint selection), but the *training signal* is binary.

### Self-supervised in the data sense, supervised in the loss sense

The paper uses "self-supervised" (paper lines 159, 164) to mean **no human-provided labels** — labels come from trajectory time indices. But the loss formulation is fully supervised cross-entropy. This is the same convention later inherited by ViNG, ViKiNG, and ViNT.

### The margin gap (M = 5) is a deliberate design choice

A naive setup would label any pair where `|i − j| ≤ ΔT` as positive and everything else as negative. Instead, SPTM **discards the mid-distance zone**:

```
positive: |i − j| ≤ 20         ← clearly close
[discarded]: 20 < |i − j| < 100  ← ambiguous, not used
negative: |i − j| ≥ 100         ← clearly far
```

Paper line 172:
> "M = 5 is a constant factor that determines the **margin between positive and negative examples**."

This margin gives the binary classifier clean training signal — pairs that are "kind of close" can confuse the {close, far} decision boundary. ViNG inherits a similar idea but with finer resolution (50 timestep bins instead of 2 classes).

### Lineage parallel — same recipe, evolving output head

The trajectory-timestamp-as-label trick is the same across all four papers in the navigation foundation-model lineage; only the prediction head changes:

| Paper | Output head | Label source | Positive criterion | Explicit negatives? |
|---|---|---|---|---|
| **SPTM (2018)** | 2-way softmax (close/far) | trajectory timestamps | `\|i−j\| ≤ 20` | yes — `\|i−j\| ≥ 100` (with margin gap discarded) |
| **ViNG (2021)** | 50-way softmax over distance bins | trajectory timestamps | `\|i−j\| ≤ d_max = 50` | yes — cross-trajectory pairs labeled `d_max` |
| **ViKiNG (2022)** | continuous regression (d, a, x) + VIB latent | trajectory timestamps + odometry | future-timestep pairs from same trajectory | **none** (generative model handles feasibility) |
| **ViNT (2023)** | continuous regression (d, a) + image-diffusion | trajectory timestamps + actions | `o_s = o_{t+d}` with `d ∈ [l_min, l_max]` | **none** (diffusion handles feasibility) |

SPTM's binary {close, far} formulation is the cleanest — but it loses information (you can't distinguish "5 steps away" from "15 steps away"). ViNG's 50-bin formulation recovers that resolution. ViKiNG and ViNT then move to continuous regression and drop the negative class entirely, relying on a generative model to ensure proposed candidates are feasible (see [[ving-learning-open-world-navigation-visual]] and [[viking-vision-based-kilometer-scale-navigation]] Reading notes for the full architectural shift).

### A subtle point about generalization

The paper trains R across many environments and reports zero-shot transfer to new ones (paper line 164). This means the Siamese network learns a generic notion of "how visually similar are pairs that are temporally close in *some* trajectory" — not environment-specific reachability. The reason this generalizes is that the local visual structure of "what views look adjacent" is shared across environments (corridors look like corridors, intersections look like intersections), even if the global maze layout is different. This same insight powers ViNG/ViKiNG/ViNT — but they explicitly inherit the recipe rather than re-deriving it.

## Limitations

- Requires a distinct **exploration phase** before navigation — not applicable to strictly zero-shot settings.
- Graph quality degrades with noisy reachability estimates; fails in visually ambiguous environments (perceptual aliasing).
- Navigation graph built from a fixed exploration pass does not update as the environment changes (static world assumption).
- No semantic understanding — the agent navigates to an image goal, not a language-described goal.
- Maze environments only; transfer to real-world cluttered scenes not demonstrated.

## Open questions

- Can the reachability network be replaced by a pre-trained visual foundation model (e.g., DINOv2 features + cosine similarity) to eliminate environment-specific training?
- How does SPTM scale to large, multi-floor buildings where exploration coverage is incomplete?
- Can the exploration phase be replaced by passive observation (e.g., a video walkthrough) rather than active random walks?
- How to handle dynamic environments where edges become invalid over time?

## My take

SPTM is a *conceptually clean* foundational paper: the semi-parametric split (non-parametric graph + parametric retrieval network) is elegant and has proven durable. The idea directly influenced LM-Nav, MapGPT, ViNT, and RoboHop — all of which use learned image embeddings to build and query topological graphs. The limitation of requiring an exploration phase is real but acceptable in many deployment scenarios (the robot explores once, then navigates many times). The absence of semantic understanding is the key gap that modern VLN systems address by layering language and scene graphs on top of topological backbones.

## Related

- [[topological-map]] — foundational concept; SPTM is a key early instantiation
- [[semi-parametric-topological-memory]] — concept page for the specific architecture
- [[lm-nav-robotic-navigation-large-pre]] — uses image-based topological graph + LLM for language-goal navigation; extends SPTM to language
- [[vint-foundation-model-visual-navigation]] — generalizes topological graph navigation as a foundation model
- [[gnm-general-navigation-model-drive-any]] — learns general navigation policy over topological graphs across robot embodiments
- [[robohop-topological-navigation]] — recent topological navigation work in this lineage
