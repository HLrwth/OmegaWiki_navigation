---
title: "Asynchronous hierarchical VLA control achieves robust real-time navigation despite high-latency remote inference"
slug: "async-hierarchical-vla-overcomes-latency-for-navigation"
status: weakly_supported
confidence: 0.70
tags: [vla, robot-navigation, edge-computing, asynchronous]
domain: Robotics
source_papers: ["hirose-et-al-2026-asyncvla"]
evidence:
  - source: "hirose-et-al-2026-asyncvla"
    type: supports
    strength: moderate
    detail: "AsyncVLA achieves 40% higher success rate than baselines in real-world navigation with up to 6 second communication delays."
conditions: "Vision-based indoor navigation with remote workstation and edge robot."
date_proposed: 2026-04-30
date_updated: 2026-04-30
---

## Statement

Asynchronous hierarchical VLA control (slow remote reasoning + fast onboard adapter) enables robust real-time navigation despite high-latency large model inference.

## Evidence summary

40% SR improvement over baselines in real-world navigation with delays up to 6 seconds (AsyncVLA).

## Conditions and scope

Requires remote workstation infrastructure. Primarily evaluated in indoor navigation.

## Linked ideas

## Open questions

- Does the approach generalize to manipulation or outdoor settings?
