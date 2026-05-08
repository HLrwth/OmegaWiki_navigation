---
title: "State-Conditioned Instruction Understanding"
aliases: ["Instruction-as-State", "dynamic instruction state", "state-conditioned instruction grounding"]
tags: [VLN, instruction-grounding, semantic-state]
maturity: emerging
key_papers:
  - instruction-state-semantic-understanding
date_updated: 2026-05-06
related_concepts:
  - topological-map
  - variable-length-episode-memory
---

## Definition

State-conditioned instruction understanding treats the language instruction as a dynamic state rather than a fixed sentence embedding. The relevant instruction tokens are updated as the agent observes new visual context and makes progress through the route.

## Why it matters

Classic VLN models often encode the instruction once, then condition action prediction on that fixed representation. That can blur which sub-instruction is currently active and when the agent should transition to the next clause.

[[instruction-state-semantic-understanding]] makes this explicit with S-EGIU: a coarse module selects the current instruction segment, a fine module grounds tokens in current visual context, and a gated update writes the result back into the instruction state.

## Open questions

The main risk is drift. If the instruction state is updated repeatedly from noisy perception, the agent can transition too early, transition too late, or gradually distort the original route semantics.
