---
title: "Topological memory without metric coordinates enables scalable navigation in unseen environments"
slug: topological-memory-without-metric-coordinates-enables
status: supported
confidence: 0.9
tags: [topological-map, navigation, memory, semi-parametric, unseen-environments, embodied-ai]
domain: "Robotics / CV"
source_papers:
  - semi-parametric-topological-memory-navigation
  - ving-learning-open-world-navigation-visual
  - rapid-exploration-open-world-navigation-latent
  - viking-vision-based-kilometer-scale-navigation
evidence:
  - source: semi-parametric-topological-memory-navigation
    type: supports
    strength: strong
    detail: "SPTM achieves 3× higher success rate than best baseline in goal-directed navigation across unseen maze environments using only connectivity edges (no metric coordinates), with just 5 min of exploration footage."
  - source: ving-learning-open-world-navigation-visual
    type: supports
    strength: strong
    detail: "ViNG (Shah et al., ICRA 2021) demonstrates real outdoor goal-reaching on a Jackal UGV with a topological graph whose nodes carry NO world coordinates (Fig. 1 caption explicitly states this). Localization and planning succeed using only learned dynamical-distance edges and image-based queries."
  - source: rapid-exploration-open-world-navigation-latent
    type: supports
    strength: strong
    detail: "RECON (Shah et al., CoRL 2021) extends the claim to outdoor open-world settings: image-only topological graph + latent-distance edges enables 80 m goal discovery in 20 minutes in unseen environments without any metric localization. AssociateToVertex performs purely image-based localization at deployment for graph reuse."
  - source: viking-vision-based-kilometer-scale-navigation
    type: supports
    strength: strong
    detail: "ViKiNG (Shah & Levine, RSS 2022) demonstrates 3 km-scale navigation in unseen environments with a topological graph whose nodes carry no metric anchoring; geographic hints (GPS, satellite, roadmap) serve only as A* heuristics, not as ground-truth coordinates. Robust to GPS error of 2-5 m (10× the robot's scale)."
conditions: "Holds in visually diverse, static environments where a short exploration phase is feasible. May degrade under perceptual aliasing or dynamic scene changes."
date_proposed: 2026-05-04
date_updated: 2026-05-05
---

## Statement

A navigation agent can effectively plan and execute goal-directed paths in previously unseen environments using a topological graph that stores only *reachability* between observations — without any metric (coordinate) information. The reachability structure alone is sufficient for shortest-path planning via graph search.

## Evidence summary

SPTM (Savinov et al., ICLR 2018) demonstrated this on 3D maze navigation benchmarks. Given 5 minutes of random-walk footage, the agent constructs a topological graph and navigates to image goals with success rates 3× above the strongest baseline. Subsequent work (LM-Nav, ViNT, GNM) adopted the same non-metric graph paradigm for more complex real-world navigation, further corroborating the claim.

## Conditions and scope

- Assumes static environment (graph edges remain valid over time).
- Requires the exploration phase to achieve reasonable coverage.
- Assumes the reachability network generalizes to novel visual observations.

## Counter-evidence

- In environments with heavy perceptual aliasing, reachability estimates are unreliable and the graph becomes unusable for planning.
- Large-scale outdoor environments may require metric anchoring for loop closure.

## Linked ideas

## Open questions

- At what environment scale does the lack of metric coordinates become a bottleneck for coverage guarantees?
- Can foundation model embeddings make the reachability function training-free?
