---
slug: film-nav-efficient-vlm-adaptation
title: "FiLM-Nav: Efficient and Generalizable Navigation via VLM Fine-tuning"
arxiv_id: 2509.16445
s2_id: "7746e512bc5c578f9f214756a88131276e056d39"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 5
year: 2025
venue: arXiv.org
importance: 1
status: landmark
maturity: 3
tags: [objectnav, open-vocabulary, vlm-finetuning, frontier-exploration, spatial-reasoning]
key_concepts: [open-vocabulary-perception, omni-modal-goal-conditioning]
related_papers: [vlfm-vision-language-frontier-maps-zero, uni-navid-video-based-vision-language]
cited_by: []
---

# FiLM-Nav: Efficient VLM Adaptation

## Problem

FiLM-Nav studies Object Goal Navigation and Open-Vocabulary ObjectNav. The paper's starting point is that many strong VLM navigation systems use foundation models zero-shot, as semantic scorers or reasoning modules, but do not directly adapt the VLM to embodied navigation decisions.

The authors ask whether a VLM can be fine-tuned into the high-level navigation policy itself: given visual trajectory history, a language or image goal, and candidate frontier views, choose the best next frontier.

## Key idea

FiLM-Nav fine-tunes a VLM to select exploration frontiers. It does not output low-level motor actions directly. Instead, it sees:

- recent egocentric visual history,
- the goal description or goal image,
- candidate frontier images labeled A/B/C/etc.,
- and a prompt asking which candidate is most promising.

The model predicts the next token corresponding to the selected frontier. A conventional mapping and low-level PointNav controller then moves the robot to that selected frontier.

This makes FiLM-Nav a middle point between zero-shot VLM frontier scoring and end-to-end VLA control: the semantic decision policy is learned, but geometry/control remain modular.

## Method

### Model

The paper uses Cobra, a 2.8B Mamba-based VLM with a frozen SigLIP ViT image encoder, a trainable projector, and a trainable Mamba language backbone. The Mamba backbone is chosen for efficiency over transformer VLMs; the paper reports lower inference time and memory in its setup.

The model can process up to 20 trajectory frames plus candidate frontier images. During closed-loop evaluation, an occupancy map and depth/odometry pipeline extract frontier candidates; FiLM-Nav chooses one; a pre-trained PointNav policy executes movement; OWLViTv2 and MobileSAM provide target detection and termination.

### Training data

Training data comes from Habitat tasks:

- ObjectNav,
- HM3D-OVON,
- ImageNav,
- and an auxiliary spatial reasoning task.

The paper builds an oracle frontier-selection dataset, rather than asking the model to imitate primitive actions. The auxiliary task asks the model to identify which candidate image lies at a relative spatial offset, strengthening the connection between visual history and spatial layout.

The reported training mix is roughly 26k ObjectNav samples, 26k OVON samples, 40k ImageNav samples, and 30k auxiliary spatial samples. Fine-tuning trains the projector and language model while keeping SigLIP frozen.

## Results

On HM3D-v0.1 ObjectNav, FiLM-Nav reports the best SPL among compared open-vocabulary methods:

| Method | Open-vocab | SR | SPL |
|---|---:|---:|---:|
| VLFM | yes | 52.5 | 30.4 |
| WMNav | yes | 58.1 | 31.2 |
| FiLM-Nav | yes | 61.7 | 37.3 |

The paper emphasizes that FiLM-Nav has lower SR than the closed-vocabulary PIRLNav baseline on HM3D-v0.1, but higher SPL. In other words, when it succeeds, it tends to take much shorter paths.

On HM3D-v0.2 ObjectNav, FiLM-Nav reports 77.0 SR / 41.3 SPL, compared with Uni-NaVid's 73.7 SR / 37.1 SPL and WMNav's 72.2 SR / 33.3 SPL.

On HM3D-OVON validation splits:

| Split | SR | SPL |
|---|---:|---:|
| Val Seen | 44.9 | 24.5 |
| Seen Synonyms | 40.1 | 23.1 |
| Val Unseen | 40.8 | 24.4 |

The paper reports state-of-the-art SPL on all three OVON splits and state-of-the-art SR on two of them. The strongest pattern is efficiency rather than pure reachability.

## Ablations

The ablation table supports the training-data story:

- ObjectNav-only training already gives strong HM3D-v0.2 performance, 74.3 SR / 38.8 SPL.
- Adding ImageNav improves OVON generalization, especially the unseen split.
- Adding OVON data improves open-vocabulary validation splits.
- Adding the auxiliary spatial task gives the full result, 77.0 SR / 41.3 SPL on HM3D-v0.2 and the best SPL across OVON splits.

The paper's interpretation is that diverse navigation data plus explicit spatial reasoning helps the VLM ground web-scale visual-language knowledge into embodied frontier decisions.

## Limitations

FiLM-Nav still depends on explicit occupancy mapping, frontier extraction, a separate low-level PointNav policy, and an external object detector/segmenter for stopping. It cannot handle stair traversal in the reported 2D frontier implementation because z-coordinate information is absent from the mapping setup.

The task scope is also limited to finding any instance of a target category. The paper does not solve instance-specific search with distinguishing attributes, multi-object instructions, or full real-robot deployment. Real-world evidence is preliminary: frontier choices on real apartment video and RealEstate10K-style POV tours, not a mobile robot success-rate study.

## Open questions

- Would a 3D frontier representation close the floor-transition failure cases without losing the method's efficiency?
- Can the same fine-tuning recipe handle relational or multi-object language goals?
- How much does OWLViTv2/MobileSAM termination limit the final success rate relative to the VLM frontier policy?

## My take

FiLM-Nav is an important contrast case for the zero-shot VLM navigation line. VLFM asks, "Can a frozen VLM score frontiers well enough?" FiLM-Nav asks, "What happens if we train the VLM on the actual frontier-choice behavior?" The answer in the paper is mostly path efficiency: SPL improves strongly because the model learns to select frontiers that lead to shorter successful paths.

This also makes FiLM-Nav different from [[uni-navid-video-based-vision-language]]. Uni-NaVid unifies tasks with a video VLA that emits actions; FiLM-Nav keeps modular mapping/control and only learns the semantic high-level frontier decision.

## Related

- [[vlfm-vision-language-frontier-maps-zero]]: Direct conceptual predecessor. VLFM uses frozen VLM frontier scoring for zero-shot semantic navigation; FiLM-Nav fine-tunes the VLM to choose frontier candidates from trajectory history.
- [[uni-navid-video-based-vision-language]]: Both adapt VLM/VLA models for embodied navigation, but Uni-NaVid outputs low-level actions across tasks while FiLM-Nav outputs high-level frontier choices.
- [[open-vocabulary-perception]]: FiLM-Nav still relies on open-vocabulary detection/segmentation for target recognition and stopping, even though its main contribution is frontier-policy fine-tuning.
