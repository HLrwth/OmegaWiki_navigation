---
slug: continuous-vln-runtime
name: "Continuous VLN Runtime"
aliases: [streaming VLN runtime, guarded action handoff, stop-and-go mitigation]
maturity: emerging
part_of:
  - long-horizon-vln
key_papers:
  - livevln-breaking-stop-go-loop
tags: [vln-ce, runtime, latency, streaming, real-robot]
---

## Overview

A continuous VLN runtime keeps executable actions available while new observations are sensed and processed. It treats latency as part of the navigation problem: even a strong policy can look poor on a real robot if every inference pass creates a visible pause.

## Key pattern

The core pattern is a short committed guard buffer plus a revisable tail. The guard buffer keeps the robot moving during the next hidden inference pass, while unreleased future actions remain editable when fresher observations arrive.

## Key paper

- [[livevln-breaking-stop-go-loop]]: wraps StreamVLN and NaVIDA with a training-free dual-thread runtime, reducing real-robot waiting time by more than 70% while preserving benchmark performance.

## Open questions

Runtime continuity has to be balanced against safety and action freshness. Larger buffers hide more latency but commit the robot to more future motion before the policy can revise the plan.
