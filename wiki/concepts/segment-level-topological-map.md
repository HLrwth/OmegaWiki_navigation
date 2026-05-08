---
slug: segment-level-topological-map
name: "Segment-Level Topological Map"
aliases: [segments-as-nodes map, segment-track map, RoboHop map]
maturity: emerging
part_of:
  - topological-map
  - open-vocabulary-perception
key_papers:
  - robohop-topological-navigation
tags: [topological-map, open-vocabulary, segmentation, objectnav]
---

## Overview

A segment-level topological map uses image segments as graph nodes rather than whole images or metric objects. Inter-image edges associate the same or similar segment across nearby frames, while intra-image edges connect neighboring segments inside a view.

## Why it matters

This representation keeps the simplicity of topological navigation while exposing semantically meaningful, open-vocabulary nodes for object-goal planning. A robot can plan a path as a sequence of hops over persistent segment tracks.

## Key paper

- [[robohop-topological-navigation]]: uses SAM segments, DINO/DINOv2 descriptors, CLIP language retrieval, graph-neighborhood descriptor aggregation, Dijkstra planning, and visual servoing to perform zero-shot segment-hopping navigation.

## Open questions

The main bottleneck is repeatable segment association under viewpoint change, repetitive structures, dynamic scenes, and imperfect segmentation.
