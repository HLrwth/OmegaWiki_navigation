---
title: "Scene Graph as Long-Term Memory for Vision-Language Navigation"
slug: "scene-graph-long-term-memory-for-vln"
status: proposed
origin: "User research direction — VLN with scene graph as persistent memory"
origin_gaps: []
tags: [scene-graph, memory, vision-language-navigation, embodied-ai]
domain: CV/Robotics
priority: 5
pilot_result: ""
failure_reason: ""
linked_experiments: []
date_proposed: 2026-04-25
date_resolved: ""
---

Provisional note: seeded from raw/notes or raw/web during /init; pending validation from ingested papers.

## Motivation

VLN agents suffer from short-horizon memory: recurrent hidden states and attended history tokens do not scale to long multi-room trajectories. Explicit scene graphs encode spatial and semantic structure in a queryable form that persists across the full trajectory, enabling the agent to recall "the kitchen is behind the living room" without replaying observation history.

## Hypothesis

An online-constructed 3D scene graph, used as a queryable long-term memory module in a VLN agent, will improve navigation success rate on long-horizon instruction-following benchmarks compared to agents that rely solely on attention over observation history.

## Approach sketch

1. Incrementally build an open-vocabulary scene graph from posed RGB-D (or monocular depth) observations as the agent navigates.
2. At each step, query the graph with the current instruction segment to retrieve relevant nodes and relations.
3. Fuse retrieved graph context into the agent's action prediction alongside local visual features.
4. Periodically prune/compress the graph to maintain constant-time query complexity.

## Expected outcome

- Improved SPL and success rate on R2R or REVERIE, especially on longer instruction sequences.
- Improved object recall in multi-step object manipulation trajectories.

## Risks

- Real-time graph construction is expensive; must run fast enough not to bottleneck action frequency.
- Open-vocabulary node grounding is noisy; hallucinated nodes could mislead planning.
- Graph queries must be differentiable or the interface must be discrete+soft-attention.

## Pilot results

(none yet — pending /init and /ingest of collected papers)

## Lessons learned
