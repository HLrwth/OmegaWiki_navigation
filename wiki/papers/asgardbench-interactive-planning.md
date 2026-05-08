---
slug: asgardbench-interactive-planning
title: AsgardBench: Interactive Planning
arxiv_id: 2603.15888
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [benchmark, interactive-planning, visual-grounding, AI2-THOR, embodied-ai, state-tracking]
key_concepts: [visually-grounded-interactive-planning]
related_papers: [pokegym-long-horizon-benchmark]
cited_by: []
---

# AsgardBench: Interactive Planning

## Problem

AsgardBench is not a navigation benchmark in the usual VLN sense. It deliberately removes navigation and low-level manipulation so it can isolate **visually grounded interactive planning**: can a model update a high-level action plan when new visual evidence contradicts its assumptions?

The paper argues that many embodied benchmarks conflate planning, perception, navigation, and motor control. Others provide detailed textual feedback that can substitute for perception. AsgardBench restricts the agent to images, action history, and lightweight success/failure signals to test whether visual observations actually drive plan repair.

## Key idea

The benchmark creates tasks where the same natural-language instruction can require different action sequences depending on object state, placement, and scene configuration. The agent generates a full plan each turn, but only the first action is executed; then the model receives updated visual observations and must replan.

This makes conditional branching central. A mug may be dirty, a sink may contain blocking items, a required plate may need cleaning, or a held object may be visually ambiguous. The benchmark asks whether models notice those changes and keep coherent task state over time.

## Method

AsgardBench is built on AI2-THOR with a high-level action abstraction. It uses Kitchens, Living Rooms, and Bathrooms.

The benchmark removes low-level control confounds:

- `FIND {object}` places the object in view, removing search/navigation.
- Interactions automatically position the agent correctly when possible.
- Container selection is abstracted when several containers of a type could work.
- The object still must be visible before interaction, so visual grounding remains necessary.

The benchmark contains **108 task instances** across **12 task types**, including coffee preparation/cleanup, microwaving potatoes, cooking eggs, making toast, slicing produce, putting away food/dishes/silverware, clearing a dining table, cleaning a mirror, and turning on a television. Variations change cleanliness, fill state, sink contents, object locations, and other scene facts.

At each turn, the model outputs a complete remaining action sequence. Only the first action is executed. The next prompt includes visual observations, past actions, and minimal success/failure feedback. Evaluation ends when all goals are met, the agent repeats loops too much, accumulates too many undoable actions, or reaches soft/hard step limits.

## Results

The paper evaluates frontier and near-frontier proprietary and open-source VLMs under image-based and text-only conditions.

The main findings:

- All but the weakest models benefit strongly from visual input, often more than doubling performance over text-only mode.
- Text-only performance stays low, unlike benchmarks such as ALFWorld where textual abstractions and structured feedback can make text-only agents competitive.
- Longer and more variable tasks tend to have lower success rates, showing the cost of long-horizon dependencies and conditional branching.
- Removing success/failure feedback hurts performance because the agent must infer action outcomes only from images.
- Providing detailed failure feedback sharply improves performance and can allow some text-only agents to match or beat image-based baseline performance. The paper treats this as evidence that detailed feedback can become a shortcut around perception.

Failure analysis shows that invalid action/object formatting is rare. Failures mostly come from undoable actions, repeated action loops, max-step termination, and visual misinterpretations such as confusing reflections or clutter for task-relevant objects.

Ablations identify several dependencies:

- Removing the hand overlay hurts all models because held-object state becomes visually ambiguous.
- Removing the "Things to Remember" memory scaffold has mixed effects; stronger models may benefit, but the scaffold is not a reliable solution.
- Providing only the current image, instead of previous plus current images, degrades performance. Short visual history helps models infer whether an action changed the state.

## Limitations

The benchmark intentionally omits navigation, grasp physics, and low-level control. That isolation makes the diagnostic clean, but it reduces ecological validity relative to full embodied tasks.

It is also limited to AI2-THOR scenes, curated objects, and relatively controlled imagery. The paper notes that broader scenes, lighting, object diversity, limited navigation, and richer memory probes would extend the benchmark.

One design choice may favor planning-oriented language models: each turn asks for a complete action sequence even though only the first action is executed. Reactive policies may not be naturally represented by this interface.

## My take

AsgardBench is valuable precisely because it is narrow. It refuses to let navigation or manipulation absorb the blame for every failure, and instead asks: did the model see the relevant state change, remember it, and revise its plan?

For this wiki, it is a useful diagnostic counterpart to long-horizon navigation papers. Many VLN failures are blamed on path planning, but this paper highlights a more general weakness: multimodal agents still struggle to maintain task state and repair plans from visual evidence.

## Related

- [[pokegym-long-horizon-benchmark]]: Both stress long-horizon visual decision making and recovery from wrong assumptions. PokeGym keeps full visual control in a game; AsgardBench removes navigation/control to isolate interactive planning.
- [[visually-grounded-interactive-planning]]: Concept page for the benchmark's target capability.
