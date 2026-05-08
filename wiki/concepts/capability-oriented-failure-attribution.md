---
slug: capability-oriented-failure-attribution
name: "Capability-Oriented Failure Attribution"
aliases: [capability-level failure attribution, capability oracle testing, CanTest]
maturity: emerging
part_of:
  - long-horizon-vln
key_papers:
  - where-did-go-wrong-failure-attribution
tags: [testing, failure-attribution, vln, safety]
---

## Overview

Capability-oriented failure attribution tries to identify which intermediate capability first caused an embodied-agent failure. Instead of labeling only the final episode outcome, it evaluates perception, memory, planning, and decision outputs with capability-specific oracles.

## Why it matters

Long navigation episodes create cascades: a perception error can corrupt memory, planning, and final action selection. A system-level failure label is therefore too coarse for debugging. Capability-level attribution turns failed trajectories into actionable diagnoses.

## Key paper

- [[where-did-go-wrong-failure-attribution]]: CanTest constructs oracles for perception, memory, planning, and decision; then uses counterfactual intervention to find the earliest failure-inducing error.

## Open questions

The main challenge is oracle construction outside simulation. Real robots need weak experts, demonstrations, human verification, safety monitors, or learned surrogate oracles to approximate the privileged signals that simulators provide.
