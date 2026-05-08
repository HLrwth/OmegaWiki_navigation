---
title: "Pure-Visual Game Benchmark"
aliases: ["pixel-only game benchmark", "visual-only embodied game evaluation"]
tags: [benchmark, embodied-vlm, game-environment, visual-control]
maturity: emerging
key_papers:
  - pokegym-long-horizon-benchmark
first_introduced: "2026"
date_updated: 2026-05-06
related_concepts:
  - long-horizon-vln
---

## Definition

A pure-visual game benchmark evaluates embodied agents that act only from RGB observations, while hidden game state is used only by an external evaluator.

This separates agent input from evaluation machinery: the model cannot read coordinates, quest flags, or symbolic maps, but the benchmark can still score success automatically.

## Key paper

- [[pokegym-long-horizon-benchmark]]: Uses GPU-texture RGB observations for agents and AOB memory scanning for evaluator-only success verification in a 3D open-world RPG.

## Why it matters

Game worlds can provide long-horizon interaction, rich visuals, and reproducible reset states. Pure-visual isolation prevents models from bypassing perception through privileged state leakage.

## Known limitations

Game competence is not robot competence. Transfer to physical navigation depends on whether the visual-control failures measured in-game correspond to real spatial-control failures.
