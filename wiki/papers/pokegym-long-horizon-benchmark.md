---
slug: pokegym-long-horizon-benchmark
title: "PokeGym: Visually-Driven Long-Horizon Benchmark"
arxiv_id: 2604.08340
s2_id:
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [benchmark, embodied-vlm, game-environment, long-horizon, visual-grounding, deadlock-recovery]
key_concepts: [long-horizon-vln, pure-visual-game-benchmark]
related_papers: [towards-long-horizon-vln, world2minecraft-occupancy-driven-scene-construction]
cited_by: []
---

# PokeGym: Long-Horizon Benchmark

## Problem

PokeGym evaluates whether VLMs can act as embodied agents in visually complex 3D environments. The paper criticizes existing benchmarks for four failure modes:

1. static perception tasks avoid interactive dynamics,
2. 2D/grid environments under-test depth and 3D spatial reasoning,
3. many 3D benchmarks expose privileged state such as coordinates or symbolic maps,
4. pure-visual game benchmarks often require expensive human evaluation.

The benchmark is built in Pokémon Legends: Z-A to combine visually rich 3D control with automated evaluation.

## Key idea

PokeGym enforces **pure visual control**: agents only receive RGB observations, while an independent evaluator checks success through Array-of-Bytes memory scanning. The game state is used only for verification, never as agent input.

The paper's main diagnostic finding is that physical deadlock recovery, not just high-level planning, is the dominant bottleneck. Stronger models may know they are stuck but still fail to escape.

## Method

### Benchmark design

PokeGym has 30 long-horizon tasks derived from 10 quests. Tasks span:

- **Navigation**: move to target locations,
- **Interaction**: interact with objects/NPCs,
- **Mixed**: combine navigation, interaction, and quest progression.

Budgets range from 180 to 360 environment steps. Episodes terminate on success or budget exhaustion.

Each task appears under three instruction granularities:

- **Visual-Guided**: procedural plan with explicit visual anchors.
- **Step-Guided**: procedural subgoals but no detailed visual anchors.
- **Goal-Only**: only the final objective; the agent must explore and decompose the task.

### Interfaces

The observation interface supplies RGB frames directly from GPU textures. Optional inputs include previous frame visual reflection and left/right views. The action interface supports either high-level discrete actions or parametric joystick control. A decision step can emit one or multiple environment actions, with total environment-step budgets kept fixed.

The evaluator uses AOB memory scanning to locate game variables such as map IDs, coordinates, and quest flags. These variables are never exposed to the agent prompt.

The benchmark also includes optional self-reflection: every `k=5` steps by default, the model summarizes recent history, updates short-term memory, and writes distilled strategies into a persistent experience library with ADD/DEL/MOD/KEEP operations.

## Results

The paper evaluates eight VLMs, including GLM-4.6V, Qwen3/3.5 variants, Claude-Sonnet-4.6, Gemini-3-Pro, and GPT-5.2, with five trials per setting.

### Capability probes

Best average SR varies by instruction granularity:

- Visual-Guided: Claude-Sonnet-4.6 is highest at 60.56 average SR, with Qwen3.5-122B at 60.00 and GPT-5.2 at 59.44.
- Step-Guided: Gemini-3-Pro leads with 74.44 average SR.
- Goal-Only: GPT-5.2 leads with 60.00 average SR.

The cross-granularity pattern is informative. Gemini-3-Pro improves when visual anchors are removed, rising from 44.45 average SR in Visual-Guided to 74.44 in Step-Guided, suggesting visual anchors can distract it. Qwen3.5-122B drops from 60.00 to 37.22, suggesting stronger reliance on explicit visual cues.

### Deadlock bottleneck

The paper measures Ineffective Moves (IM): movement commands that produce no displacement. IM is negatively correlated with success across all instruction granularities, with Pearson correlations `r = -0.57`, `-0.65`, and `-0.52`, all with `p < 0.001`.

Failure diagnosis defines four categories:

- **Unaware Deadlock**: the agent is stuck but believes progress is happening.
- **Aware Deadlock**: the agent recognizes the trap but cannot recover.
- **Lost**: the agent moves but does not find the goal.
- **Execution Failure**: the agent sees the target but fails the physical interaction or approach.

The paper reports a model-tier split: weaker open models are dominated by Unaware Deadlocks, while GPT-5.2 more often shows Aware Deadlocks.

### Interventions and ablations

For GPT-5.2, textual feedback that the model is stuck lowers average SR from 58.70 to 43.33. Forced physical recovery helps more: Forced Back raises average SR to 62.22 and reduces average steps to 85.38.

Visual context has mixed effects. Temporal visual reflection consistently helps or maintains SR; adding previous-frame reflection without left/right views raises Mixed SR from 33.33 to 73.33. Left/right views strongly help Interaction but can hurt Navigation.

Self-reflection is capability-dependent. Gemini-3-Pro improves from 58.70 to 65.93 average SR with reflection, but weaker models do not consistently benefit, and reflection does not improve Mixed tasks.

## Limitations

PokeGym depends on a commercial game and does not distribute ROMs, keys, firmware, or proprietary assets. Researchers must legally obtain and dump their own game copy.

The benchmark is a game environment, not a robot platform. It is excellent for visual control, partial observability, and embodied failure diagnosis, but transfer to robot dynamics is not automatic.

The failure diagnosis uses GPT-5.2 as an automatic judge for failed trajectories. The paper validates it against human labels with Micro-F1 0.7368 and Jaccard 0.6425, but the labeling process is still partly model-mediated.

## Open questions

- Can explicit spatial recovery policies solve Aware Deadlocks without sacrificing long-horizon plan consistency?
- How well do PokeGym deadlock metrics predict failures in physical robot navigation?
- What visual context compression avoids overload while preserving useful temporal and peripheral cues?

## My take

PokeGym is interesting because it refuses the easy route: no coordinates, no symbolic map, no human judge in the loop. The agent has to act from pixels, but evaluation is still automatic.

The deadlock analysis is the keeper. It reframes embodied VLM failure as a low-level spatial-control problem hiding under high-level reasoning. A model can "understand" the quest and still fail by repeatedly walking into the same piece of geometry.

## Related

- [[towards-long-horizon-vln]]: Both evaluate long-horizon embodied decision making. LHPR-VLN focuses on multi-stage VLN in robot simulators; PokeGym focuses on pure-visual control and automated game-state evaluation.
- [[world2minecraft-occupancy-driven-scene-construction]]: Both use game-like environments for embodied AI. World2Minecraft constructs Minecraft scenes from occupancy; PokeGym uses an existing 3D RPG to stress-test VLM control.
