---
title: "Semi-parametric Topological Memory"
aliases: ["SPTM", "semi-parametric memory", "non-metric topological memory"]
tags: [navigation, memory, topological-map, graph, semi-parametric, reachability, embodied-ai]
maturity: stable
key_papers:
  - semi-parametric-topological-memory-navigation
  - ving-learning-open-world-navigation-visual
  - rapid-exploration-open-world-navigation-latent
  - viking-vision-based-kilometer-scale-navigation
first_introduced: "Savinov et al., ICLR 2018 (arXiv 1803.00653)"
date_updated: 2026-05-05
related_concepts:
  - topological-map
---

## Definition

Semi-parametric topological memory (SPTM) is a navigation memory that combines a **non-parametric graph** (observation nodes + reachability edges) with a **parametric deep network** (reachability estimator). The graph stores visual observations at key locations and the connectivity between them — no metric coordinates required.

Formally: G = (N, E) where N = {o_i} are recorded observations and (o_i, o_j) ∈ E iff R(o_i, o_j) > τ for reachability network R.

## Intuition

The "semi" in semi-parametric: the *what-is-stored* (graph of raw frames) is non-parametric and grows with the environment, while the *how-to-query* (the reachability function) is a fixed parametric network trained once and applied everywhere.

This mirrors landmark-based navigation in animals: an animal remembers specific places (non-parametric) but uses a learned judgment of proximity and reachability to connect them (parametric).

## Variants

| Variant | Reachability signal | Graph node type |
|---------|-------------------|-----------------|
| Original SPTM (2018) | Siamese CNN on image pairs | Raw frame crops |
| ViNG (2021) | Cross-entropy classifier over discretized timesteps + negative mining | Real outdoor camera frames |
| RECON (2021) | VIB latent-distance decoder | Ego observations |
| LM-Nav (2022) | CLIP embedding cosine sim | Keyframe images |
| ViNT (2023) | Transformer temporal-distance head | Goal images |
| RoboHop (2024+) | Foundation model features | Feature maps |

## Known limitations

- Requires an explicit **exploration phase** to populate the graph.
- Fails under **perceptual aliasing** (visually identical locations that are navigably distinct).
- The graph is static — does not handle dynamic environments.
- Navigation goal must be an image; no language grounding in the base formulation.

## Open problems

- Can the parametric reachability function be replaced by frozen foundation model features (DINOv2, CLIP) without any fine-tuning?
- How to handle incremental graph updates when the environment changes?
- How to fuse the topological backbone with semantic (scene graph) memory for language-goal navigation?

## Key papers

- [[semi-parametric-topological-memory-navigation]] — original paper, introduces SPTM
- [[ving-learning-open-world-navigation-visual]] — ViNG: operationalizes SPTM for real outdoor robots from offline data; introduces negative mining and graph pruning
- [[rapid-exploration-open-world-navigation-latent]] — RECON: extends ViNG with VIB latent-goal sampling for exploration in unseen environments
- [[viking-vision-based-kilometer-scale-navigation]] — ViKiNG: extends RECON with physical A* search and learned geographic-hint heuristics; km-scale navigation; the framework ViNT inherits in Section 4
