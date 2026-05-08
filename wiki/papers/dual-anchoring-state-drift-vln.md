---
slug: dual-anchoring-state-drift-vln
title: "Dual-Anchoring: Addressing State Drift in Vision-Language Navigation"
arxiv_id: 2604.17473
s2_id: "c426b6b63b72a0bd9d654953293e984f6600f304"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 1
year: 2026
venue: arXiv
importance: 3
status: landmark
maturity: 3
tags: ["vision-language-navigation", "state-drift", "video-llm", "long-horizon-vln"]
key_concepts: [state-drift-vln, variable-length-episode-memory, long-horizon-vln]
related_papers:
  - history-aware-multimodal-transformer-vision-language
  - think-global-act-local-dual-scale
  - navigation-world-models
cited_by: []
---

# Dual-Anchoring: Addressing State Drift in Vision-Language Navigation

## Problem

The paper argues that Video-LLM navigation agents suffer from **state drift** in long-horizon VLN: their internal state decouples from what has actually been completed and what has actually been seen. It separates this into two failure modes:

- **Progress Drift:** the agent loses track of which instruction sub-goals are completed versus still pending.
- **Memory Drift:** the history representation degrades, so visited landmarks and earlier visual evidence stop constraining the next decision.

The target setting is continuous VLN with monocular RGB observations, natural-language instructions, and low-level actions such as `move_forward`, `turn_left`, `turn_right`, and `stop`.

## Key idea

Dual-Anchoring adds two explicit state-regularization signals to a Video-LLM VLN agent. Instruction Progress Anchoring makes the model verbalize a structured prefix/suffix view of the instruction, while Memory Landmark Anchoring trains a landmark-centric world model to reconstruct object-centric landmark features from the agent's visual history. The point is not just to add more history tokens; it is to force the history representation to remain aligned with instruction progress and persistent landmarks.

## Method

- **Backbone:** the implementation builds on StreamVLN with an LLaVA-Video style Video-LLM navigation policy.
- **Instruction Progress Anchoring (IPA):** the model is co-trained to predict progress descriptions together with the navigation action, maximizing the likelihood of both the progress text and action conditioned on the instruction and observation history.
- **Progress-data generation:** the authors use Qwen3-VL as an offline annotator. They overlay frame indices and executed actions as visual kinematics prompts, sample instruction intervals, use dual-step reasoning, then refine the answer so the completed part is a verbatim contiguous prefix of the original instruction.
- **Memory Landmark Anchoring (MLA):** Qwen3 decomposes instructions into atomic sub-goals; Qwen3-VL identifies the first appearance frame for each landmark; a strict temporal-ordering filter removes inconsistent landmark frames; SAM extracts high-resolution object-centric features for the selected landmark frame.
- **Landmark-Centric World Model:** a learnable spatial query decoder projects the Video-LLM output history to a compact latent, uses cross-attention from spatial queries, and predicts the SAM feature map of the recent landmark with an MSE loss.
- **Training data:** the full recipe combines 180K R2R/RxR/EnvDrop navigation trajectories, a 155K ScaleVLN subset, 3.6M progress-description samples, 937K grounded-landmark samples, 240K DAgger correction rollouts, 400K VideoQA samples, and 230K MMC4 image-text samples.
- **Training stages:** stage 1 trains with navigation plus Dual-Anchoring losses; stage 2 adds DAgger and generalist vision-language fine-tuning while keeping anchoring objectives active for navigation batches.

## Results

- On **R2R-CE Val Unseen**, StreamVLN reports NE 4.98, OSR 64.2, SR 56.9, SPL 51.9. Dual-Anchoring reports NE 4.15, OSR 69.2, SR 65.6, SPL 62.1.
- On **RxR-CE Val Unseen**, StreamVLN reports NE 6.22, SR 52.9, SPL 46.0. Dual-Anchoring reports NE 4.42, SR 61.7, SPL 53.3.
- The component ablation on R2R-CE Val Unseen shows complementary gains. With all datasets, the baseline is SR 56.9/SPL 51.9; +IPA gives 60.8/55.1; +MLA gives 62.5/57.3; both gives 65.6/62.1.
- Under the controlled standard-mixture setting, the same pattern holds: baseline SR 40.8/SPL 37.4, +IPA 45.4/41.1, +MLA 47.7/43.3, both 49.5/44.9.
- The trajectory-length analysis shows the benefit grows with distance. Relative SR improvement increases from +10.7% on short episodes to +24.7% on long episodes; relative SPL improvement increases from +12.6% to +33.2%.
- The generated-data quality check reports that visual kinematics prompting lowers hallucination rate from 8.13% to 6.04% and raises logical consistency score from 1.71 to 4.26. For grounded landmark data, mined frames contain the target landmark 75.6% of the time versus 13.9% for random sampling.
- The real-world deployment is qualitative: a Unitree Go2 with an Intel RealSense D435i streams observations to NVIDIA H20 GPUs, and a model trained only in Matterport3D is deployed without real-world fine-tuning.

## Limitations

- The anchoring data is generated by a multi-model annotation pipeline, so the method inherits the reliability limits of Qwen3/Qwen3-VL, SAM, instruction decomposition, and temporal filtering.
- Real-world evidence is qualitative rather than a large quantitative hardware benchmark.
- The method assumes navigation instructions can be represented as ordered sub-goals and landmarks; instructions with non-linear constraints, social norms, or dynamic-object dependencies may need richer state structure.
- The paper addresses Video-LLM state drift, not the separate latency problem that appears in edge VLA deployment.

## Open questions

- Can progress and landmark anchoring be made online, rather than relying on large offline generated datasets?
- Would the landmark reconstruction target work better with 3D scene-graph memory or object permanence signals instead of SAM image features alone?
- Can the same state-drift formulation apply to open-world robot navigation policies such as GNM/ViNT/OmniVLA, where goals may be images, poses, or language rather than step-by-step VLN instructions?

## My take

This is a useful bridge between classical VLN memory work and newer Video-LLM agents. The important move is that it names the failure as state drift and then splits it into progress and memory, which makes the fix more diagnostic than "add longer context." For our lineage, it is a reminder that long temporal context is not automatically grounded unless the model is trained to keep specific state variables alive.

## Related

- [[state-drift-vln]] (concept)
- [[history-aware-multimodal-transformer-vision-language]]: both emphasize navigation history. HAMT improves sequential history modeling, while Dual-Anchoring adds explicit progress and landmark supervision to prevent the history from drifting.
- [[think-global-act-local-dual-scale]]: both use structure beyond raw observation history. Dual-Scale Graph Transformer reasons over graph structure for VLN, while Dual-Anchoring supervises the internal state of a Video-LLM with progress and landmark anchors.
- [[navigation-world-models]]: both use predictive auxiliary structure for navigation. Navigation World Models learn video-level dynamics and action-conditioned futures, while Dual-Anchoring predicts landmark-centric SAM features as a memory regularizer.
