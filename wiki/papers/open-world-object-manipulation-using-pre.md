---
title: "Open-World Object Manipulation using Pre-Trained Vision-Language Models"
slug: "open-world-object-manipulation-using-pre"
arxiv: "2303.00905"
venue: "CoRL"
year: 2023
tags: [open-vocabulary, manipulation, VLM, zero-shot, object-grounding, mobile-manipulator]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "9976672fd95dd1b7579117a01957f5a0c46e9d01"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 221
keywords: [MOO, open-world manipulation, VLM, novel object, finger pointing, object grounding, Google DeepMind]
domain: Robotics
code_url: "https://robot-moo.github.io/"
cited_by: []
---

## Problem

Robots trained on demonstrations cannot generalize to object categories they've never seen first-hand. Human instructions refer to a vast vocabulary of objects, most of which robots have never interacted with.

## Key idea

MOO (Manipulation of Open-World Objects): uses a frozen pre-trained VLM to extract object-identifying information from the language command and image. The robot policy is conditioned on the current image, instruction, and VLM-extracted object information. Trained on 106 objects, 59k demos — generalizes zero-shot to novel object categories, new environments, and non-language modalities (finger pointing, reference image).

## Method

Frozen VLM used for open-vocabulary object grounding (no fine-tuning). Language-conditioned policy conditioned on VLM object location outputs. Training: 106 objects, 59k demonstrations on real mobile manipulator. Generalization: novel objects, novel environments, finger-pointing and reference-image modalities, navigation + manipulation extension.

## Results

Zero-shot generalization to wide range of novel object categories and environments on real hardware. Demonstrated on mobile manipulator (Google DeepMind). Extends to non-language object specification and open-world navigation+manipulation.

## Limitations

Frozen VLM is a bottleneck — limited by VLM's knowledge. Relies on accurate object grounding from VLM prompts. Performance degrades if VLM's visual grounding is imprecise.

## Open questions

- How does MOO scale to instruction-following that requires multi-step reasoning about novel objects?
- Can the finger-pointing modality generalize to socially natural HRI scenarios?

## My take

Elegant use of frozen VLMs for semantic grounding without task-specific VLM fine-tuning. The finger-pointing and reference-image extensions demonstrate real-world flexibility. Mostly a manipulation paper but relevant to navigation as it extends to open-world nav+manipulation.

## Related

- [[open-vocabulary-perception]]
- [[llm-skill-affordance-grounding]]

## Claims

- supports: [[zero-shot-vlm-generalizes-better-to-unseen-environments]]
