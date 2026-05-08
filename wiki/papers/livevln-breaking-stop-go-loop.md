---
slug: livevln-breaking-stop-go-loop
title: LiveVLN: Breaking Stop-and-Go Loop
arxiv_id: 2604.19536
s2_id: 
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [vln-ce, runtime, streaming, real-robot, latency]
key_concepts:
  - continuous-vln-runtime
  - long-horizon-vln
related_papers:
  - uni-navid-video-based-vision-language
  - asyncshield-edge-adapter-vla
cited_by: []
---

# LiveVLN: Breaking Stop-and-Go Loop

## Problem

LiveVLN studies a deployment problem that standard VLN metrics often hide: strong navigators can still move in a visibly stop-and-go manner because their runtime blocks on the sense-inference-execution loop. After each observation, the controller waits for sensing, transmission, preprocessing, and VLM/VLA inference before it can continue moving.

The paper argues that this is a structural runtime bottleneck, not just an action-generation-cost problem. If the current action continuation runs out before the next continuation arrives, the robot idles, even when the policy itself is competent.

## Key idea

LiveVLN is a training-free runtime wrapper for compatible pretrained VLM navigators that output multi-step action continuations. It overlaps execution with the next sense-and-inference pass so the robot keeps a short executable action buffer while future actions are refreshed in the background.

The runtime state has three parts:

- **Executed actions:** actions already consumed since the last handoff.
- **Guard buffer:** the committed prefix currently released to the controller.
- **Revisable tail:** future actions not yet released, so they can be overwritten when a newer observation arrives.

This lets the system commit only enough future action to cover latency, while keeping the rest of the plan open to correction.

## Method

LiveVLN replaces serialized sense -> inference -> execution with a dual-thread runtime:

- Thread A executes the current guard buffer.
- Thread B senses a new observation and runs the navigator to refresh the next continuation.
- If the refresh finishes before the guard buffer is exhausted, the runtime hands off: the old guard becomes executed history, the refreshed prefix becomes the new guard, and the remaining continuation stays revisable.

The guard size is chosen in wall-clock time, not just action count. Each action unit has an estimated controller-side duration. LiveVLN maintains an exponential moving estimate of recent sense-and-inference latency, adds a safety margin, and releases the shortest prefix whose predicted execution time covers that budget. If inference misses the guard deadline, the controller can emit a backup action or stop.

The method does not retrain the backbone. It assumes the navigator can condition on the newest observation plus committed guard context and can output an ordered multi-step continuation. The paper tests this with StreamVLN and NaVIDA.

## Results

On R2R and RxR VLN-CE validation-unseen, LiveVLN preserves benchmark performance under matched checkpoints:

| Method | R2R SR / SPL | RxR SR / SPL / nDTW |
|--------|--------------|---------------------|
| StreamVLN extra-data | 56.4 / 50.2 | 54.4 / 45.4 / 63.7 |
| StreamVLN + LiveVLN | 57.2 / 50.0 | 53.7 / 44.5 / 63.0 |
| NaVIDA | 61.4 / 54.7 | 57.4 / 49.6 / 67.0 |
| NaVIDA + LiveVLN | 59.9 / 53.9 | 56.7 / 49.2 / 67.3 |

The real-robot continuity gains are much larger. On a Unitree G1 deployment with matched scene/checkpoints:

| Runtime | Wait time | Episode time | Wait ratio | Pause count | Stop within 2m |
|---------|-----------|--------------|------------|-------------|----------------|
| StreamVLN | 7.32s | 41.98s | 17.4% | 6.75 | 15/40 |
| StreamVLN + LiveVLN | 1.63s | 36.71s | 4.4% | 0.80 | 16/40 |
| NaVIDA | 10.64s | 34.90s | 30.5% | 9.25 | 12/40 |
| NaVIDA + LiveVLN | 2.89s | 28.06s | 10.3% | 1.20 | 12/40 |

The paper reports waiting-time reductions of 77.7% for StreamVLN and 72.8% for NaVIDA, and wall-clock episode-time reductions of 12.6% and 19.6% respectively. A NaVIDA ablation shows that simply increasing inference frequency makes things worse: "blocking with more rounds" raises the wait ratio to 52.2%, while full LiveVLN lowers it to 10.3%. The key is overlap plus guarded handoff, not more refreshes by itself.

## Limitations

LiveVLN applies to navigators that already emit multi-step action continuations. It is not a general wrapper for single-action policies unless they can be modified to expose a continuation interface.

The runtime trades action freshness against continuity. A larger guard hides latency but commits more actions before the next observation can revise them; a smaller guard preserves reactivity but risks stalls. The method's safety therefore depends on good action-duration estimates, latency estimates, and backup behavior.

The real-world study is strong for a runtime paper but still limited to compatible backbones and a shared deployment setup. It reduces waiting; it does not make the underlying policy safer or more semantically correct.

## My take

LiveVLN is valuable because it separates navigation intelligence from deployment smoothness. Two systems can have similar SR/SPL and still feel very different on a robot if one exposes every inference delay as a pause.

For this wiki, it sits next to model-centric systems like NaVIDA and UniNaVid as a runtime layer: it does not ask for a better VLM, but asks how actions should be released so the robot can keep moving while the VLM thinks.

## Related

- [[uni-navid-video-based-vision-language]] and NaVIDA-style systems are compatible with the multi-step continuation assumption; LiveVLN wraps such policies rather than replacing their model.
- [[asyncshield-edge-adapter-vla]] also treats latency and asynchronous execution as first-class deployment constraints, but focuses on edge adaptation/safety for VLA systems, while LiveVLN is a VLN runtime handoff mechanism.
