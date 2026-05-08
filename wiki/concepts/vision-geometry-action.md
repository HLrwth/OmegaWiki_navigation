---
title: "Vision-Geometry-Action"
aliases: ["VGA", "dense geometry action model", "geometry-action driving"]
tags: [autonomous-driving, geometry, trajectory-planning, world-model]
maturity: emerging
key_papers: ["zuo-et-al-2026-dvgt"]
first_introduced: "2026"
date_updated: 2026-05-06
related_concepts: ["world-model-supervision-for-navigation", "navigation-world-model", "scene-graph"]
---

## Definition

Vision-Geometry-Action is a driving-model paradigm where dense 3D geometry is the intermediate representation between visual input and action. Instead of predicting sparse perception labels or language descriptions, the model reconstructs pointmaps and ego motion while predicting the future trajectory.

## Intuition

Driving is a continuous 3D control problem. Language can describe a scene, but it often drops the metric detail needed for collision avoidance and trajectory generation. Dense geometry keeps that detail in the learning objective.

## Key papers

- [[zuo-et-al-2026-dvgt]]

## My understanding

For robot navigation, VGA is interesting as a possible auxiliary supervision pattern: train a policy to preserve metric structure that is useful for action, even if the deployed planner is not a full autonomous-driving stack.
