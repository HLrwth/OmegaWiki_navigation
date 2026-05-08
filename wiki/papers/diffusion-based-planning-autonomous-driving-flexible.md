---
title: "Diffusion-Based Planning for Autonomous Driving with Flexible Guidance"
slug: "diffusion-based-planning-autonomous-driving-flexible"
arxiv: "2501.15564"
doi: "10.48550/arXiv.2501.15564"
venue: "ICLR"
year: 2025
tags: [autonomous-driving, diffusion-planning, trajectory-planning, classifier-guidance, closed-loop-planning, nuplan]
importance: 3
date_added: 2026-05-08
source_type: pdf
s2_id: "0e584f3839c070c53ace35b182b9bc852bac3861"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 115
keywords: [Diffusion Planner, autonomous driving, nuPlan, classifier guidance, DiT, closed-loop planning, trajectory generation]
key_concepts: [diffusion-based-driving-planning]
related_papers:
  - zuo-et-al-2026-dvgt
  - li-et-al-2025-spacedrive
  - navigation-world-models
  - nomad-goal-masked-diffusion-policies-navigation
domain: Robotics
code_url: "https://github.com/ZhengYinan-AIR/Diffusion-Planner"
cited_by: []
---

## Problem

Autonomous-driving planners must generate safe, comfortable, human-like trajectories in closed loop. The paper argues that imitation-learning planners struggle with three linked issues:

- human driving behavior is multi-modal, so a single regression target can average incompatible futures;
- out-of-distribution scenes often force learning-based planners to rely on rule-based refinement or fallback modules;
- safety, comfort, speed, and drivable-area preferences are hard to balance with fixed auxiliary losses.

The target setting is **closed-loop planning**, not just open-loop trajectory prediction. The planner repeatedly observes a vectorized driving scene, predicts the ego trajectory for the next 8 seconds, and is evaluated by rolling out in nuPlan-style simulation.

## Key idea

Treat autonomous-driving planning as **conditional diffusion over future trajectories**. Diffusion Planner jointly denoises:

- the ego vehicle future trajectory, which is the actual plan, and
- neighboring-vehicle future trajectories, which act as prediction targets and help the model learn interaction.

The second key idea is **flexible guidance at inference time**. After training one diffusion planner, the user can add differentiable energy functions for target speed, comfort, collision avoidance, or staying inside the drivable area. The gradient of those energies modifies the denoising score, steering the sampled trajectory without retraining and without a hand-written rule-based refinement stack.

## Method

### Task formulation

The model receives a driving-scene condition `C`, including current vehicle states, historical trajectories, lane/map information, static objects, and route/navigation lanes. It generates a future trajectory tensor `x` for the ego vehicle and selected neighboring vehicles.

Each future state keeps only the quantities needed by the downstream controller:

```text
state = (x, y, sin(yaw), cos(yaw))
```

The paper selects the nearest neighboring vehicles and jointly predicts their future trajectories. This is an unusual but important design: prediction is not a separate head or auxiliary loss; it is part of the same denoised sample as the ego plan.

### Architecture

| Component | Role |
|---|---|
| Noised future trajectories | The diffusion variable. The model learns to denoise future trajectories of the ego and neighboring vehicles. |
| Current vehicle state | Concatenated with each future vehicle trajectory as a starting-point constraint; ego velocity/acceleration are excluded because prior work and the ablation suggest they create shortcuts. |
| Neighbor history encoder | Vectorized neighboring-vehicle histories are processed with an MLP-Mixer. |
| Lane/map encoder | Vectorized lane polylines, traffic-light status, and speed limits are processed with a separate MLP-Mixer. |
| Static object encoder | Static object coordinates, heading, size, and category are encoded by an MLP. |
| Transformer encoder | Aggregates all scenario representations into a condition `Q_f`. |
| Cross-attention fusion | Noised trajectory tokens attend to `Q_f`. |
| Route fusion | Route-lane information is encoded by an MLP-Mixer, added to the diffusion timestep condition, and applied through adaptive layer norm. |

The backbone is DiT-style: denoising trajectory tokens are fused with scene and route conditions through transformer blocks.

### Diffusion objective

Training follows the standard diffusion idea: corrupt future trajectories with noise, then train the model to recover the data distribution. The paper presents the model as learning the score/denoising function for the joint future trajectory distribution:

```text
p_theta(x | C)
```

where `x` contains both ego planning and neighboring-vehicle prediction. The payoff is that a single diffusion model can represent multiple plausible driving futures, instead of committing to one averaged regression trajectory.

### Classifier guidance

The guidance mechanism is the most distinctive part of the paper. It starts from the trained diffusion planner's original distribution `q_0(x)` and defines a preferred target distribution:

```text
p_0(x) proportional to q_0(x) * exp(-E(x))
```

where `E(x)` is a differentiable energy that scores an undesired property. During denoising, the gradient of this energy changes the score so samples move toward preferred behaviors.

The paper uses training-free, differentiable guidance energies:

| Guidance energy | What it encourages |
|---|---|
| Target speed | Keep the average generated speed inside a chosen speed range. |
| Comfort | Penalize states that exceed comfort limits such as jerk/acceleration thresholds. |
| Collision avoidance | Penalize small signed distances or overlaps between ego and neighboring-vehicle boxes. |
| Drivable area | Penalize deviations outside lane/drivable regions. |

Unusual-method note: this is not rule-based post-processing that takes a finished trajectory and repairs it. The guidance is applied inside diffusion sampling, so it changes the trajectory generation process itself. The paper shows that guidance terms can be composed: for example, collision guidance alone may evade a rear-approaching vehicle by leaving the road, while adding drivable-area guidance keeps the avoidance maneuver on-road.

### Closed-loop implementation

The practical recipe includes several details that matter:

- perturb the current state during training for robustness;
- interpolate future trajectories after perturbation so the transition is physically feasible;
- convert data to an ego-centric coordinate frame;
- z-score normalize because longitudinal and lateral ranges differ strongly;
- use DPM-Solver for faster reverse diffusion;
- use low-temperature sampling for more deterministic closed-loop planning.

The paper reports planning the next 8 seconds at 10 Hz while also predicting neighboring vehicles, with about 20 Hz inference on one A6000 GPU. The appendix lists 10 denoising steps, 32 neighboring vehicles as input, 10 predicted neighboring vehicles, 21 past timestamps, 70 lanes, 25 navigation lanes, hidden dimension 192, and 3 encoder/decoder blocks.

## Results

### nuPlan closed-loop planning

Scores are closed-loop nuPlan scores; higher is better. `NR` is non-reactive mode and `R` is reactive mode. The paper separates learning-based methods from rule/hybrid methods because many rule/hybrid methods use strong planner priors or refinement.

| Method | Type | Val14 NR | Val14 R | Test14-hard NR | Test14-hard R | Test14 NR | Test14 R |
|---|---|---:|---:|---:|---:|---:|---:|
| PlanTF | learning | 84.27 | 76.95 | 69.70 | 61.61 | 85.62 | 79.58 |
| PLUTO w/o refine.* | learning | 88.89 | 78.11 | 70.03 | 59.74 | 89.90 | 78.62 |
| Diffusion Planner | learning | **89.87** | **82.80** | **75.99** | **69.22** | 89.19 | **82.93** |
| PDM-Hybrid | hybrid | 92.77 | 92.11 | 65.99 | 76.07 | 90.10 | 91.28 |
| PLUTO | hybrid | 92.88 | 76.88 | 80.08 | 76.88 | 92.23 | 90.29 |
| Diffusion Planner w/ refine. | hybrid/post-processed | **94.26** | **92.90** | **78.87** | **82.00** | **94.80** | **91.75** |

`*` means the baseline uses pre-searched reference lines or additional proposals, giving it extra planning prior knowledge. The key result is that Diffusion Planner without refinement is strongest among the listed learning-based methods on most splits. With the same external refinement module appended, it becomes competitive with or above rule/hybrid baselines.

### Delivery-vehicle dataset

The authors also collect about 200 hours of Haomo.AI delivery-vehicle data and convert it into the nuPlan format. The vehicle is smaller than a nuPlan car, runs slower, can use bike lanes, and interacts more with pedestrians/cyclists.

| Method | Score | Collisions | TTC | Drivable | Comfort | Progress |
|---|---:|---:|---:|---:|---:|---:|
| PDM-Closed | 80.95 | 86.51 | 80.00 | 100.0 | 97.21 | 97.47 |
| PDM-Hybrid | 80.72 | 86.50 | 77.00 | 100.0 | 92.50 | 99.00 |
| PLUTO | 83.49 | 88.95 | 85.64 | 99.45 | 94.47 | 97.79 |
| PlanTF | 90.89 | 95.00 | 90.50 | 99.50 | **96.00** | 99.50 |
| PLUTO w/o refine. | 87.77 | 92.69 | 87.64 | 99.44 | 97.19 | 98.88 |
| Diffusion Planner | **92.08** | **96.00** | **91.00** | **100.0** | 94.00 | **100.0** |

This is important because the dataset changes embodiment and traffic rules, not just scenario split. Diffusion Planner transfers better than several methods tuned around nuPlan-style vehicle behavior.

### Ablations

| Ablation on nuPlan Test14 | Planner score |
|---|---:|
| Base Diffusion Planner | **89.19** |
| w/o z-score normalization | 85.02 |
| w/o interpolation | 83.78 |
| w/o augmentation | 76.53 |
| w/ state dropout encoder | 82.90 |
| w/ ego state | 78.65 |
| w/o current state | 81.11 |

The ablation says the method is not "diffusion alone." The training-data handling is central: perturbation plus physically feasible interpolation, ego-centric coordinates, and z-score normalization are all needed. Another non-obvious result is that directly feeding ego velocity/acceleration hurts closed-loop planning, likely by allowing shortcut learning.

## Limitations

- The planner is **not end-to-end from raw camera images**. It relies on vectorized map information and detections/tracks of neighboring vehicles.
- Classifier guidance requires differentiable energy functions. It works well for speed, comfort, collision, and drivable-area terms, but less easily for high-level semantic preferences that are hard to differentiate.
- The paper notes weak lateral flexibility for learning-based planners when large lateral movement is required, partly because datasets are dominated by straight-driving cases and partly because the model outputs planned trajectories rather than low-level throttle/brake/steering.
- With refinement, the method becomes a hybrid system again. The most conceptually clean claim is the no-refinement learning-based result.
- It is an autonomous-driving planner, not a robot navigation policy. It assumes HD-map/vector inputs and vehicle detections that indoor or small-robot navigation often lacks.

## Open questions

- How would this compare directly to [[zuo-et-al-2026-dvgt]]-style dense-geometry action models under the same driving benchmark?
- Can diffusion guidance be adapted to robot navigation constraints, such as social distance, keep-right rules, or sidewalk preference, without relying on HD maps?
- Does guidance remain stable under poor detection/tracking, since collision and drivable energies depend on structured inputs?
- Is the 10-step sampling budget acceptable on lower-power onboard hardware?

## My take

This is a useful canonical paper for autonomous-driving diffusion planning. It is more directly about **closed-loop planning** than many diffusion-motion-prediction papers: the ego plan is executed in simulation, and the neighboring-vehicle predictions are learned jointly because they improve interaction.

The key connection to the navigation wiki is the **guidance pattern**. NoMaD uses diffusion to represent multi-modal local robot actions; Diffusion Planner uses diffusion to represent multi-modal driving trajectories and then steers sampling with differentiable safety/preference energies. That looks like a promising bridge for future robot navigation policies: generate diverse plausible local futures, then guide them with constraints that are easier to write down than to learn from demonstrations.

## Related

- [[zuo-et-al-2026-dvgt]]: wiki-level contrast. DVGT-2 is also an autonomous-driving trajectory model and uses truncated diffusion heads, but its core claim is dense Vision-Geometry-Action supervision from multi-view cameras. Diffusion Planner instead works on vectorized driving-scene inputs and focuses on closed-loop diffusion sampling plus classifier guidance.
- [[li-et-al-2025-spacedrive]]: wiki-level contrast. SpaceDrive keeps a VLM and improves coordinate handling with 3D positional encodings; Diffusion Planner avoids language/VLM coordinate generation and directly denoises trajectory distributions.
- [[navigation-world-models]]: both use diffusion models for planning, but NWM predicts future egocentric observations for navigation/world modeling, while Diffusion Planner directly generates structured vehicle trajectories.
- [[nomad-goal-masked-diffusion-policies-navigation]]: conceptual cousin. NoMaD applies action diffusion to local visual robot navigation; Diffusion Planner applies trajectory diffusion and classifier guidance to autonomous driving.
- [[diffusion-based-driving-planning]] (concept)
