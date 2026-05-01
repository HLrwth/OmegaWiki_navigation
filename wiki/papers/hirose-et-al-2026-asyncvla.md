---
title: "AsyncVLA: An Asynchronous VLA for Fast and Robust Navigation on the Edge"
slug: "hirose-et-al-2026-asyncvla"
arxiv: ""
venue: "arXiv"
year: 2026
tags: [vla, robot-navigation, edge-computing, asynchronous, hierarchical-control, real-time]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: ""
keywords: ["AsyncVLA", "asynchronous control", "Edge Adapter", "hierarchical control", "communication delay", "OmniVLA"]
domain: Robotics
code_url: "https://asyncvla.github.io"
cited_by: []
---

## Problem

Large VLA models have high inference latency (seconds), breaking the control loop in dynamic environments and making them unsafe for real-time edge deployment.

## Key idea

AsyncVLA decouples semantic reasoning from reactive execution: a large VLA runs remotely to provide high-level guidance, while a lightweight onboard Edge Adapter refines actions at high frequency to bridge latency gaps.

## Method

Joint end-to-end finetuning of the base VLA (OmniVLA 8.27B) and a compact Edge Adapter (ViT). At inference, the base VLA runs on a workstation (slow outer loop) and the Edge Adapter runs on the robot (fast inner loop). A trajectory re-weighting strategy prioritizes dynamic interactions during training.

## Results

40% higher success rate than state-of-the-art baselines in real-world navigation with communication delays up to 6 seconds.

## Limitations

Requires a remote workstation and communication infrastructure. Edge Adapter quality degrades under very long delays. Limited to vision-based navigation.

## Open questions

How does AsyncVLA perform under intermittent connectivity? Can the architecture generalize to manipulation tasks?

## My take

Elegant practical solution to the VLA latency problem. The hierarchical fast-slow design mirrors classical control theory. 40% SR improvement is large. Directly extends OmniVLA to edge deployment.

## Related

- [[hirose-et-al-2025-omnivla]] (extends)
