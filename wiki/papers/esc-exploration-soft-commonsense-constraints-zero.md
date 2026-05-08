---
title: "ESC: Exploration with Soft Commonsense Constraints for Zero-shot Object Navigation"
slug: esc-exploration-soft-commonsense-constraints-zero
arxiv: ""
venue: ICML
year: 2023
tags: [zero-shot-navigation, object-navigation, commonsense-reasoning, VLM, LLM, soft-logic, embodied-ai]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "6710e66648fe6846397ccecf72478effb44d7bc1"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 221
keywords: [ESC, zero-shot object navigation, soft commonsense constraints, soft logic predicates, MP3D, HM3D, RoboTHOR]
domain: Robotics
code_url: ""
cited_by: []
---

## Problem

Zero-shot object navigation (ZSON) requires finding novel objects in unknown environments without navigation training. Existing methods rely on large-scale training in visual environments with labeled objects, generalizing poorly to novel categories. A method that can transfer commonsense knowledge to navigation without any environment-specific training is needed.

## Key idea

ESC (Exploration with Soft Commonsense Constraints) uses: (1) a pre-trained VLM for open-world visual grounding (detecting target objects), and (2) a pre-trained commonsense LM for reasoning about which rooms or areas are likely to contain a target object. Commonsense knowledge is converted into **soft logic predicates** that guide exploration without hard constraints, enabling flexible and efficient navigation.

## Method

1. **VLM for Object Grounding**: Use a pre-trained vision-language model to detect target objects in observations with open-world prompting.
2. **Commonsense LM for Room Reasoning**: Query a commonsense language model (e.g., GPT-3) about which rooms/areas are likely to contain the target object.
3. **Soft Logic Predicates**: Convert commonsense reasoning outputs into probabilistic navigation scores (soft constraints) that bias exploration toward likely rooms while remaining flexible.
4. **Exploration Strategy**: Frontier-based exploration weighted by soft logic predicates from commonsense reasoning.

## Results

- 288% relative Success Rate improvement over CoW (Gadre et al., 2023) on MP3D benchmark
- State-of-the-art ZSON results on MP3D, HM3D, and RoboTHOR without any navigation training
- Demonstrates that commonsense knowledge transfer effectively guides zero-shot exploration

## Limitations

- Relies on pre-trained models that may have biases or fail for unusual object-room associations
- Soft logic predicates are hand-designed; may not capture all useful commonsense patterns
- Performance still lags behind fully trained navigation agents in known environments

## Open questions

- Can richer commonsense knowledge (e.g., scene graphs) further improve ZSON?
- How does ESC perform in outdoor or industrial settings with different room structures?

## My take

Strong zero-shot object navigation approach. The soft logic predicate framework elegantly converts LLM commonsense knowledge into navigation-usable signals without hard constraints. The 288% SR improvement over CoW is impressive. A good baseline reference for the ZSON sub-field.

## Related

- [[zero-shot-navigation]] — primary task domain
- [[object-goal-navigation]] — closely related navigation task
- [[open-vocabulary-perception]] — uses open-vocabulary VLM for object detection
