---
title: "Object Goal Navigation using Goal-Oriented Semantic Exploration"
slug: "object-goal-navigation-using-goal-oriented"
arxiv: "2007.00643"
venue: "NeurIPS"
year: 2020
tags: [object-goal-navigation, semantic-map, modular-navigation, exploration, embodied-ai]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: "62516303058a1322450b58e4cd778ab873b5e531"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 716
keywords: [Goal-Oriented Semantic Exploration, ObjectNav, semantic map, episodic memory, semantic prior, Habitat]
domain: Robotics
code_url: "https://devendrachaplot.github.io/projects/semantic-exploration"
cited_by: []
---

## Problem

End-to-end learning methods for ObjectNav struggle with long-horizon exploration and planning; they memorize training environments rather than learning generalizable semantic priors about object-room co-occurrence.

## Key idea

Goal-Oriented Semantic Exploration (SemExp): a modular system that builds an episodic semantic map from observations and uses learned semantic priors (object co-occurrence in a scene) to direct exploration efficiently toward the goal object category. Won the CVPR-2020 Habitat ObjectNav Challenge.

## Method

Modular pipeline: (1) Semantic map: 2D occupancy + semantic category channels maintained over the episode (episodic memory). (2) Long-term policy: predicts long-term navigational subgoal based on semantic map and goal category. (3) Short-term policy: local navigation to the subgoal. Semantic priors: learned from training data; encode which rooms/regions are likely to contain the goal object. Domain-agnostic design enables real-robot transfer.

## Results

Outperforms end-to-end and modular map-based baselines on Habitat ObjectNav. Wins CVPR-2020 Habitat ObjectNav Challenge. Transfers to real mobile robot with similar performance.

## Limitations

Semantic map requires accurate pose estimation. Semantic priors learned from training data may not generalize to very different room configurations. Closed-vocabulary: does not handle novel object categories.

## Open questions

- Can semantic priors be replaced by language models for open-vocabulary ObjectNav?
- How does real-world mapping noise affect long-horizon performance?

## My take

A landmark paper establishing the modular semantic map + semantic prior approach for ObjectNav. The episodic semantic map with learned priors is conceptually clear and empirically strong. Influenced subsequent work on object-goal navigation with foundation models.

## Related

- [[topological-map]]
- [[scene-graph]]
- [[open-vocabulary-perception]]

## Claims

- supports: [[modular-semantic-maps-outperform-end-to-end-objectnav]]
