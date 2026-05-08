---
slug: freqcache-accelerating-embodied-vln
title: FreqCache: Accelerating Embodied VLN
arxiv_id: 2604.24391
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [VLN, inference-acceleration, token-caching, frequency-domain, R2R-CE, VLA]
key_concepts: [frequency-guided-token-caching]
related_papers: [uni-navid-video-based-vision-language, agentvln-agentic-vln]
cited_by: []
---

# FreqCache: Accelerating Embodied VLN

## Problem

Modern VLN/VLA agents can be accurate but expensive because they repeatedly run large vision-language models at every navigation step. Token caching is attractive because it is training-free and reuses visual token computations across time, but the paper argues that ordinary visual-domain token caching is poorly matched to navigation.

The paper identifies three navigation-specific failure modes:

- **Viewpoint migration**: robot motion shifts image patches, so position-wise visual matching misses reusable structure.
- **Edge unawareness**: cache rules based on global visual similarity may reuse tokens near obstacle edges, door frames, or other safety-critical details.
- **Temporal variation**: scene complexity changes over time, but fixed cache budgets do not adapt between simple hallways and cluttered rooms.

## Key idea

FreqCache uses frequency-domain signals to decide which visual tokens can be reused.

The paper's core claim is that the frequency domain exposes stable and cheap cues that are hard to get from raw visual-domain matching:

- amplitude spectra are robust to spatial shifts caused by viewpoint migration,
- high-frequency energy highlights edge-related patches that should be refreshed,
- spectral entropy acts as a lightweight proxy for scene complexity and therefore for the cache budget.

This makes FreqCache a plug-in runtime acceleration method rather than a new navigation policy.

## Method

FreqCache has three modules.

**1. Migration-aware token cache establishment**

For consecutive frames/features, the method computes 2D FFT amplitude and phase spectra. If global amplitude-spectrum similarity falls below a threshold, the scene is treated as a severe transition and the cache is flushed. If the structure is stable, phase correlation estimates spatial displacement between frames. Tokens inside the aligned region become eligible for reuse; tokens outside it are recomputed.

**2. Edge-related token identification and cache refresh**

The current frame is partitioned into patches. For each patch, FreqCache applies block-wise 2D DCT plus a high-pass filter and computes high-frequency energy. Patches whose energy exceeds `mean + lambda * std` are treated as edge-related and forced to refresh. This is intended to avoid reusing stale tokens around collision-relevant boundaries.

**3. Temporal adaptive cache budget determination**

The method computes spectral entropy from the amplitude spectrum. Low-entropy scenes, such as simple corridors, allow more aggressive reuse. High-entropy scenes, such as cluttered or visually complex rooms, receive a smaller reuse budget and therefore more fresh computation. The reuse ratio is mapped with a decreasing exponential function bounded by `alpha_min` and `alpha_max`.

The final reusable token set must satisfy both alignment and non-edge conditions, then FreqCache selects the lowest-edge-energy candidates under the dynamic budget. The implementation overlaps FFT/DCT/entropy computation with model inference using a three-process GPU dispatch design.

## Results

The paper evaluates FreqCache on **InternVLA-N1**, a 7B VLA based on Qwen2.5-VL, on **R2R** in the **VLN-CE** continuous simulator. It compares against no cache, VLN-Cache with multiple hyperparameter settings, and a naive frequency baseline.

Navigation accuracy on R2R-CE:

| Method | NE | OS | SR | SPL |
|--------|----|----|----|-----|
| No token cache | 4.05 | 70.7 | 64.3 | 58.5 |
| Best VLN-Cache setting by SPL in table | 3.93 | 71.4 | 63.1 | 57.6 |
| Naive frequency baseline | 5.42 | 65.2 | 53.4 | 48.5 |
| FreqCache | 4.05 | 76.0 | 63.0 | 57.2 |

The accuracy result is nuanced: FreqCache does not beat the no-cache model on SR/SPL, but it keeps degradation small while improving OS. The main result is efficiency:

| Method | Latency | Step speedup | Episode speedup | Token reuse |
|--------|---------|--------------|-----------------|-------------|
| No token cache | 637 ms/step | 1.00x | 1.00x | 0% |
| VLN-Cache variants | 412-419 ms/step | 1.52-1.55x | 1.52-1.55x | 31-36% |
| Naive frequency baseline | 588 ms/step | 1.08x | 1.09x | 15.2% |
| FreqCache | 401 ms/step | 1.59x | 1.59x | 53.5% |

The reported overhead of the frequency modules is only 2.54 ms/step, because the frequency processing is parallelized and overlapped with the main model path.

Ablations support the paper's design claims:

- Removing migration-aware alignment drops SR by 2.8 and reduces speedup to 1.05x.
- Removing edge-aware refresh gives slightly higher speedup, but SR drops by 4.2 and SPL by 4.4, consistent with unsafe over-reuse.
- Replacing adaptive budget with a fixed 30% reuse ratio reduces speedup to 1.52x and slightly reduces accuracy.

## Limitations

FreqCache is an acceleration method, not a navigation-reasoning method. It relies on the underlying VLN/VLA model to make good decisions.

The evaluation is also narrow: one main model family (InternVLA-N1), one main benchmark setting (R2R-CE), and one GPU class (A100 40GB). The frequency assumptions are plausible and useful, but robustness across other architectures, camera setups, motion blur, depth noise, and real robots remains to be shown.

The naive frequency baseline performs badly, which is useful evidence that "use frequency features" is not enough. The reported gains depend on the full alignment + edge refresh + entropy budget design.

## My take

FreqCache belongs to the deployment side of VLN research. It does not change what the agent knows, but it makes large VLN/VLA inference less painfully expensive.

The strongest idea is using frequency-domain structure as a navigation-aware cache policy: shifts, edges, and scene complexity are exactly the things a moving robot has to care about. I would connect it to Uni-NaVid's online token merge as part of a broader efficiency thread, but FreqCache is more explicitly safety-aware because it protects edge tokens.

## Related

- [[uni-navid-video-based-vision-language]]: Uni-NaVid uses online token merging for efficient video-based navigation. FreqCache is also an efficiency method, but it focuses on training-free token caching and uses frequency-domain signals for alignment, edge refresh, and adaptive budget selection.
- [[agentvln-agentic-vln]]: AgentVLN reports strong R2R-CE/RxR-CE results with a VLM-plus-skills architecture. FreqCache targets a different bottleneck: reducing per-step VLA inference latency in continuous VLN.
- [[frequency-guided-token-caching]]: Concept page for the paper's cache policy.
