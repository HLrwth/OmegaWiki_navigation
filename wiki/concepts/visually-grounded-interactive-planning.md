---
title: "Visually Grounded Interactive Planning"
aliases: ["interactive plan adaptation", "perception-conditioned planning", "visual plan repair"]
tags: [embodied-ai, planning, visual-grounding, benchmarks, state-tracking]
maturity: emerging
key_papers:
  - asgardbench-interactive-planning
date_updated: 2026-05-06
related_concepts:
  - long-horizon-vln
  - variable-length-episode-memory
---

## Definition

Visually grounded interactive planning is the ability to revise a high-level action plan during execution based on visual observations and action outcomes.

## Why it matters

Many embodied benchmarks allow agents to exploit text priors, detailed feedback, or fixed action templates. Real agents need to notice when assumptions are wrong: an object is dirty, a container is occupied, the held-object state changed, or a prior action did not have the expected effect.

[[asgardbench-interactive-planning]] isolates this capability by removing navigation and low-level manipulation while preserving visual state changes and conditional plan branches.

## Open questions

The main open problem is reliable state maintenance. Prompted memory summaries help inconsistently; stronger systems may need explicit state trackers tied tightly to visual evidence.
