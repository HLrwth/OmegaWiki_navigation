---
title: "RP-SG: Relation Prediction in 3D Scene Graphs for Unobserved Objects Localization"
slug: "ying-et-al-2024-rp"
arxiv: ""
venue: "IEEE Robotics and Automation Letters"
year: 2024
tags: [scene-graph, object-navigation, spatial-reasoning, graph-neural-network, robotics]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "d3a5f9417d3c0f977c6d09b34909cfcb71d6f364"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 3
keywords: ["3D scene graph", "relation prediction", "unobserved object localization", "GNN", "imbalanced loss"]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Mobile robots need to locate unobserved objects efficiently. Prior work uses co-occurrence probabilities on 2D maps but cannot predict precise spatial relations (containment, support) between objects in a specific scene configuration, limiting search efficiency.

## Key idea

Leverage a 3D scene graph as a compact environment representation and train a GNN to predict spatial relations between observed landmark objects and an unobserved target. A novel focal-style loss addresses the heavy imbalance of non-existent vs. existent links.

## Method

Build a 3D scene graph from RGB-D scans (nodes = objects, edges = candidate relations). A GNN-based relation prediction model predicts which spatial relations hold in the current configuration. Predicted relations guide the robot's search trajectory toward the most probable regions. A custom loss re-weights rare positive links to handle class imbalance.

## Results

Outperforms probabilistic co-occurrence baselines on 3RScan and real-world robot experiments. Relation-aware search reduces unnecessary exploration steps compared to map-probability methods.

## Limitations

Requires pre-built 3D scene graph; no incremental online construction. Performance degrades when scene deviates from training distribution. Only evaluated in indoor domestic environments.

## Open questions

Can the GNN adapt online as new objects are observed? How does relation prediction scale to larger, more cluttered scenes?

## My take

Solid engineering contribution. Using 3D scene graphs for relation-aware object search is more expressive than flat co-occurrence maps. The imbalanced-loss contribution is practical. Moderate impact (RA-L 2024); strong relevance to semantic object-goal navigation.

## Related

- [[scene-graph]] (concept)
