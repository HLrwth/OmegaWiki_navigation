---
title: "LeLaN: Learning A Language-Conditioned Navigation Policy from In-the-Wild Videos"
slug: "lelan-learning-language-conditioned-navigation-policy"
arxiv: "2410.03603"
venue: "CoRL"
year: 2024
tags: [language-conditioned-navigation, object-navigation, in-the-wild-video, data-augmentation, foundation-model, visual-navigation]
importance: 4
date_added: 2026-05-07
source_type: web
s2_id: "49ccd30c63eedc35ba3c460a0042eff8fc5d5e92"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 37
keywords: [LeLaN, language-conditioned navigation, in-the-wild videos, action-free video, object navigation, NoMaD, VLM, LLM, SAM]
key_concepts: [web-scale-human-trajectory-learning, open-vocabulary-perception]
related_papers:
  - nomad-goal-masked-diffusion-policies-navigation
  - vint-foundation-model-visual-navigation
  - gnm-general-navigation-model-drive-any
  - cows-pasture-baselines-benchmarks-language-driven
domain: Robotics
code_url: "https://learning-language-navigation.github.io/"
cited_by: []
---

## Problem

Language-conditioned navigation policies need examples that pair egocentric observations, natural-language goals, and robot actions. Such data is expensive to collect on robots. Web/egocentric videos are much larger and more diverse, but they usually have no language labels and no robot actions.

## Key idea

LeLaN turns action-free egocentric video into language-conditioned object-navigation training data. It uses foundation models to annotate objects, language prompts, object poses, and collision-aware robot actions, then trains a compact policy for last-mile navigation to visible target objects.

## Method

- **Data sources:** the paper uses indoor robot navigation data, about 100 hours of YouTube tour videos, and human-walking video. The project/abstract reports over 130 hours of annotated egocentric data, including robot observations, YouTube tours, and human walking.
- **Language annotation:** frames are segmented with Segment Anything; image crops are described by an open-source VLM; GPT-3.5 generates object-navigation prompts such as "go to X" when the detection is judged usable.
- **Object pose estimation:** monocular depth models estimate 3D point clouds, and masked point-cloud medians give object poses for the language targets.
- **Action generation:** a robotic foundation model for navigation is used to generate collision-avoidant action sequences toward each target object. The project page states this distills NoMaD's navigation foundation model behavior for collision avoidance.
- **Training objective:** the policy takes current/previous observations and a language prompt, then predicts virtual linear/angular velocity sequences. Its loss combines object reaching, collision avoidance, and smoothness.
- **Longer-horizon use:** LeLaN is a last-mile object-navigation policy; for far targets it can be paired with topological memory and ViNT-style graph navigation before switching to LeLaN near the target.

## Results

- The paper reports over 1000 real-world trials and claims LeLaN outperforms state-of-the-art robot navigation methods on zero-shot language-conditioned object navigation.
- It is designed for edge compute and reports roughly 4x faster inference than heavier foundation-model baselines.
- Reported qualitative/task evaluations include diverse language instructions, noisy instructions, following a dynamic target such as a pedestrian, multiple similar objects, cross-embodiment transfer, and collision avoidance.

## Limitations

- LeLaN focuses on last-mile object navigation where the target is visible or becomes visible after graph navigation; it is not itself a full open-world semantic exploration system.
- The language/action labels are synthetic and depend on the upstream VLM, LLM, depth estimator, segmentation model, and navigation foundation model.
- It distills foundation-model behavior into a smaller policy, so it inherits both strengths and blind spots from those annotation models.

## Connection to OmniVLA

OmniVLA uses LeLaN as the language-grounding component of its training mixture:

- The OmniVLA table includes the LeLaN mixture with language modality, object poses, and NoMaD-generated synthetic action labels.
- OmniVLA adds LeLaN-specific object-reaching and smoothness objectives during training, masking the object-reaching term to LeLaN samples.
- OmniVLA samples the training mixture at LeLaN:GNM:Frodobots:BDD-V = 4:1:1:1, so LeLaN is intentionally upweighted to balance the scarcity of language-conditioned navigation data.
- In OmniVLA's real-world language evaluation, OmniVLA substantially outperforms LeLaN, suggesting that LeLaN provides language/object supervision while the larger omni-modal VLA contributes stronger shared representations and cross-modal transfer.

## Related

- [[nomad-goal-masked-diffusion-policies-navigation]]: LeLaN uses a navigation foundation model/NoMaD-style teacher to generate collision-aware action labels.
- [[vint-foundation-model-visual-navigation]]: LeLaN uses ViNT-style topological navigation for long-distance graph navigation before last-mile object approach.
- [[gnm-general-navigation-model-drive-any]]: part of the same Berkeley/Levine navigation data lineage and a data ancestor for the robot navigation foundation models used in labeling.
- [[cows-pasture-baselines-benchmarks-language-driven]]: CoW is a major zero-shot language-driven object navigation baseline; LeLaN trains a policy instead of relying on CLIP scoring at runtime.
- [[hirose-et-al-2025-omnivla]]: consumes LeLaN's language/object/action annotations inside an omni-modal VLA training mixture.
