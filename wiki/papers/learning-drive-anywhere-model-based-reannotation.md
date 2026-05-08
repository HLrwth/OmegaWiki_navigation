---
title: "Learning to Drive Anywhere with Model-Based Reannotation"
slug: "learning-drive-anywhere-model-based-reannotation"
arxiv: "2505.05592"
venue: "IEEE RA-L"
year: 2025
tags: [visual-navigation, reannotation, imitation-learning, passive-data, cross-embodiment, topological-map]
importance: 4
date_added: 2026-05-07
source_type: web
s2_id: "b3d10c0c04c4e82bf8ded0ae97b0182d1cccd8bf"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 12
keywords: [MBRA, Model-Based ReAnnotation, LogoNav, FrodoBots-2K, passive data, action relabeling, long-horizon navigation]
key_concepts: [model-based-reannotation, web-scale-human-trajectory-learning, topological-map]
related_papers:
  - gnm-general-navigation-model-drive-any
  - vint-foundation-model-visual-navigation
  - lelan-learning-language-conditioned-navigation-policy
domain: Robotics
code_url: "https://model-base-reannotation.github.io/"
cited_by: []
---

## Problem

General visual navigation needs far more diverse data than curated robot datasets can provide. Crowd-sourced teleoperation and web videos are abundant, but the actions are noisy, delayed, inconsistent, or missing. Direct behavior cloning from those labels can teach the robot bad driving habits or actions that do not match the target robot.

## Key idea

Model-Based ReAnnotation (MBRA) trains a short-horizon, goal-image-conditioned expert model with a robust model-based objective, then uses that model to relabel passive trajectories with cleaner action chunks. The reannotated data is distilled into **LogoNav**, a long-horizon policy conditioned on visual goals or GPS waypoints.

The important detail is that MBRA does **not** simply learn an inverse dynamics model that copies noisy actions. It treats the noisy trajectory as evidence of a useful future state, then asks: what action chunk would make a ground robot reach that nearby future state while staying smooth and collision-free?

## Method

### Data roles

| Data source | Role in MBRA |
|---|---|
| GNM mixture, about 60 hours | Clean behavior/action-space anchor. These datasets have richer sensors and more accurate labels, so they teach reasonable ground-robot navigation behavior. |
| FrodoBots-2K, about 2,000 hours raw | Broad state/environment coverage from crowd-sourced remote teleoperation, but actions and state estimates are noisy. |
| EKF-filtered FrodoBots subset, about 700 hours | Main passive robot data after smoothing pose estimates and removing long-paused segments. Still too noisy for direct behavior cloning. |
| LeLaN YouTube videos, 100 hours in evaluation | Action-free in-the-wild videos used to test whether MBRA can generate labels beyond robot teleoperation logs. |

The clean and noisy datasets do not have to be the exact same embodiment. What matters is a shared ground-robot motion abstraction: planar linear/angular velocity and integrated SE(2)-style pose chunks. MBRA can tolerate different wheeled/legged bodies because the learned action labels live above raw motor commands, but very different motion regimes, such as car dashboard video in OmniVLA's BDD-V case, require custom constraints and reannotation.

### Where the clean data is used

The paper's notation separates the large noisy/passive dataset `D_n` from a smaller clean dataset `D*`. The clean dataset is not used as paired supervision for each noisy FrodoBots trajectory. Instead, it enters in two places:

| Stage | Are clean actions direct labels? | Clean data role | Why it matters |
|---|---|---|---|
| MBRA short-horizon relabeler training | **No, not as the main target.** The relabeler is optimized with `J_mbl`, not behavior cloning on dataset actions. | Train the relabeler on `D*` together with `D_n`. For each sampled snippet, the model receives `O_c`, `O_g`, and a relative future target pose `p_g`. Clean action commands may appear as previous-action context for delay-aware inputs, but the predicted action chunk is judged by the model-based rollout objective. | Clean snippets provide reliable future-pose targets and examples of good navigation transitions, such as staying on paths and avoiding collisions. This makes the model-based objective less underconstrained. |
| LogoNav long-horizon policy training | **Yes.** This stage is imitation learning. | After MBRA reannotates the noisy dataset, LogoNav is trained on MBRA-generated labels for `D_n` and co-trained with the high-quality dataset `D*`, whose labels are already trusted. | This keeps the final long-horizon policy anchored to accurate, embodiment-compatible robot actions while still benefiting from the much broader FrodoBots coverage. |

So the clean data is an anchor, but not in the sense of "matched clean/noisy pairs." In the MBRA relabeler stage, clean actions are **not** the direct supervised action target; clean trajectories mainly provide reliable `O_c -> O_g -> p_g` snippets and good transition structure. In the LogoNav stage, clean actions **are** used as trusted imitation labels, alongside MBRA-generated labels for the noisy data.

The ablation supports this interpretation. MBRA can already learn useful relabeling from EKF-filtered FrodoBots alone, but the best short-horizon result comes from combining GNM with the full filtered FrodoBots data. GCP, which imitates actions more directly, is much more fragile under raw or filtered FrodoBots action noise.

### Preprocessing: EKF gives target poses, not final labels

For FrodoBots-2K, the paper first runs a classical state-estimation cleanup step. It uses a bidirectional Extended Kalman Filter (EKF) to fuse noisy raw actions, wheel-speed measurements, GPS, and compass heading into a smoother estimate of the robot's position. It also removes data where the robot pauses for a long time.

This does **not** solve the label problem. The paper says EKF helps produce less noisy action estimates, but the result remains too noisy for direct training. Its main use in MBRA is to estimate relative future target poses:

```text
current frame O_c
future frame O_g, sampled up to N_g = 20 steps, about 7 seconds ahead
EKF-smoothed trajectory -> relative target pose p_g from O_c to O_g
```

So filtered actions are not the main target for the MBRA relabeler. The key target is the future pose `p_g`; MBRA then learns the action chunk that should reach it.

### Short-horizon relabeler

The short-horizon MBRA policy `pi_s(O_c, O_g)` is goal-image-conditioned. It receives:

- current observation and goal observation,
- a short observation history,
- system delay length `L`,
- previous action commands from the delay window.

It outputs an action chunk of `N = 8` steps at `3 Hz`. Each action is a linear and angular velocity command. The delay inputs matter because FrodoBots is remotely teleoperated over the internet; without delay awareness, a policy can overshoot or oscillate around short-horizon targets.

### Model-based objective

MBRA trains this relabeler with a differentiable forward model rather than direct imitation of the noisy command labels.

The predicted velocity chunk is rolled out through a unicycle-style dynamics model:

```text
predicted actions: a_i = (v_i, omega_i)
unicycle rollout -> virtual poses p_hat_i
```

Here the forward model `f` is a **fixed differentiable rollout model**, not a learned neural world model. It takes the current observation `O_c` and the predicted short-horizon action chunk `{a_i}` from `pi_s`, then returns rollout states `{s_hat_i}`:

```text
{s_hat_i} = f(O_c, {a_i})
```

In this paper, `f` has three pieces:

| Piece of `f` | What it does |
|---|---|
| Unicycle kinematics | Integrates each predicted `(v_i, omega_i)` command into a virtual planar pose `p_hat_i`. This is the main dynamics model. |
| Collision estimator | Uses monocular depth from the current RGB observation to build approximate 3D points, then checks whether the robot footprint at each virtual pose would collide with those points. |
| Smoothness calculator | Computes `Delta a_i = a_{i+1} - a_i` for the predicted command sequence. |

The paper states that `f` is not modified during training. Gradients pass through `f` to update the policy `pi_s`, but the unicycle/collision/smoothness model itself is fixed.

The rollout state used in the loss has three components:

```text
s_hat_i = [p_hat_i, c_hat_i, Delta a_i]
s_ref   = [p_g,     0,       0]
```

| Term | Meaning | Where it comes from |
|---|---|---|
| `p_hat_i` | virtual pose after rolling out predicted actions | unicycle integration of predicted velocities |
| `c_hat_i` | collision score at that virtual pose | 3D points estimated from the current RGB image using a monocular depth model, then checked against the robot footprint |
| `Delta a_i` | action change between adjacent predicted commands | predicted action sequence |
| `p_g` | desired relative future pose | EKF-smoothed trajectory between current and future frames |

The objective is:

```text
min J_mbl = sum_i ||s_ref - s_hat_i||^2
```

One uncommon detail: the same final reference state `s_ref = [p_g, 0, 0]` is used for **every** rollout step `i`. This is not a trajectory-tracking loss with separate intermediate labels. Conceptually it behaves like:

```text
sum_i (
  ||p_g - p_hat_i||^2
  + ||c_hat_i||^2
  + ||Delta a_i||^2
)
```

So the pose term softly pulls each intermediate virtual pose toward the final target pose, while the other terms demand no collision and smooth action changes at every step. This should be read as an optimal-control-like running cost that encourages reaching the nearby goal quickly and smoothly, not as a hard requirement that every intermediate state already equal the final pose.

This means the target collision label is not annotated by humans; it is simply `0`, meaning no collision. The collision penalty is self-supervised geometry from the depth estimate and robot footprint.

This is why MBRA is better described as **amortized optimal-control-style relabeling**. The network predicts the velocity chunk directly; there is no separate online MPC solver. During training, gradients flow through the forward model so the network learns to output chunks that reach the future pose, avoid visible obstacles, and stay smooth.

### Reannotation and LogoNav

After training, MBRA is frozen and used to generate new action labels for passive trajectories:

```text
noisy/passive trajectory
-> choose current frame O_c and nearby future frame O_g
-> MBRA predicts cleaner short-horizon action chunk a_s
-> store a_s as the synthetic label
```

LogoNav is then trained by imitation learning on these MBRA-generated action chunks. For long-horizon pose goals, LogoNav replaces the visual current/goal encoder with an MLP over the local goal pose. Its action space is integrated 2D pose commands, following the ViNT-style navigation-policy setup; at inference a PD controller converts generated pose commands into velocity commands for the actual robot.

The overall flow is:

```text
EKF-smoothed poses -> target pose p_g
MBRA model-based objective -> cleaner short-horizon actions
LogoNav behavior cloning -> long-horizon visual/GPS navigation
```

### Long-horizon policy learning pipeline

LogoNav is the final policy the paper deploys for long-distance navigation. It is trained after the MBRA relabeler has produced cleaner short-horizon action labels.

The training sample construction changes from the short-horizon MBRA setup:

| Component | Short-horizon MBRA relabeler | Long-horizon LogoNav |
|---|---|---|
| Goal type | Future goal image `O_g` | Relative 2D goal pose `p_g`, from GPS outdoors or tracking-camera pose indoors |
| Goal distance | Up to `N_g = 20` frames, about 7 seconds / roughly 3 m | Up to `N_g = 100` frames, about 33 seconds / roughly 50 m |
| Output | 8-step velocity chunk `(v, omega)` | 8-step integrated 2D pose/action chunk |
| Supervision | Model-based rollout loss `J_mbl` | Imitation loss `J_il` on MBRA-generated action chunks plus trusted clean labels |

For FrodoBots data, the label-generation path is:

```text
trajectory snippet
-> choose current frame O_c
-> choose farther future goal pose p_g
-> use frozen MBRA pi_s to generate an 8-step clean action chunk
-> train LogoNav to imitate that chunk
```

LogoNav's input is no longer a current/goal image pair. The paper replaces the visual goal encoder used by the image-goal MBRA model with an MLP that encodes the relative local goal pose. The policy therefore conditions on:

- current visual observation and history,
- relative goal pose `p_g`,
- previous action/history context following the same action-chunk setup.

The long-horizon training objective is imitation learning:

```text
J_il = action imitation loss between LogoNav output and target action chunk
```

For noisy `D_n`, the target action chunk is generated by the frozen MBRA relabeler. For clean `D*`, the paper says LogoNav is trained jointly on the high-quality dataset as well, so those trusted labels remain part of the imitation training.

At deployment, LogoNav is not asked to drive 300 m in one prediction. It repeatedly receives a relative local goal pose, predicts an 8-step pose/action chunk, and the robot tracks those commands. For very long routes, the system evaluates sequences of subgoals, roughly 80 m apart; when the robot is within 5 m of the current subgoal, it switches to the next one.

### Difference from topological-map navigation

LogoNav is quite different from the SPTM/ViNG/GNM/ViNT-style topological-map lineage. Those methods typically get long-horizon behavior by combining a local goal-conditioned policy with an explicit graph or memory of visual places:

```text
current image -> localize in graph -> choose next visual subgoal -> drive locally
```

LogoNav instead learns a pose-conditioned local policy:

```text
current image + relative 2D goal pose -> predict local action/pose chunk
```

This means the final goal does not need to be visible in the current observation. The RGB image supplies local traversability and scene context; the relative pose supplies direction and distance. With enough diverse robot data and MBRA-cleaned local labels, the policy can learn behaviors such as staying on paths, avoiding visible obstacles, and turning when the scene geometry allows, even though the long-range target is only a simple 2D pose.

The tradeoff is that LogoNav has not removed all long-horizon structure. It no longer needs an explicit visual topological memory for the local policy, but it still depends on external pose goals/subgoals from GPS, a tracking camera, or a route provider. A good mental model is: LogoNav is a learned local GPS/pose waypoint follower trained from broad robot data, not an image-goal topological planner.

## Results

- LogoNav with MBRA reannotation achieves 0.857 goal success and 0.924 coverage on long-horizon pose-conditioned tasks, outperforming baselines using raw actions, EKF-filtered actions, visual SLAM, VPT, GCP, or NoMaD.
- The policy handles goals beyond 300 m in previously unseen indoor/outdoor environments and is evaluated across six cities on three continents.
- The short-horizon MBRA policy can also be used as an image-goal navigation controller with topological memory.
- Cross-embodiment evaluations include deployments on a Unitree Go1 quadruped and a Roomba-style Vizbot prototype.
- The paper also tests using 100 hours of action-free YouTube videos listed by LeLaN, showing MBRA's relevance beyond robot teleoperation logs.
- The short-horizon ablation is the clearest evidence for the method: GCP collapses when trained on raw FrodoBots actions, EKF filtering helps only partly, while MBRA trained with GNM plus filtered FrodoBots reaches perfect goal success/subgoal coverage in the reported eight-environment evaluation.

### What the ablation says about labels

| Training signal | Interpretation |
|---|---|
| Raw FrodoBots actions | Too noisy for direct imitation; GCP can deteriorate badly. |
| EKF-filtered actions | Better than raw, but still not clean enough as final labels. |
| GNM only | Strong clean anchor but less broad visual/environment coverage. |
| GNM + filtered FrodoBots with MBRA | Best combination: clean behavior prior plus large noisy state coverage, converted into better synthetic labels by the model-based relabeler. |

## Limitations

- MBRA still depends on a smaller clean dataset to teach good navigation objectives and embodiment-compatible behavior.
- Reannotation quality depends on visual/pose assumptions: EKF pose estimates, monocular depth, and the unicycle/footprint model can all be wrong.
- Embodiment mismatch is only handled insofar as the data can be expressed in a shared planar navigation abstraction. Very different dynamics or speed regimes need normalization or custom reannotation constraints.
- The method is mainly about producing better low-level labels, not about high-level semantic instruction following.
- The model-based objective does not explicitly encode all social or semantic preferences. The paper argues those behaviors are inherited indirectly from teleoperator trajectories, but they are not guaranteed by the objective itself.

## Connection to OmniVLA

OmniVLA inherits MBRA as its main action-reannotation mechanism:

- **FrodoBots-2K:** OmniVLA trains with MBRA-generated synthetic actions for FrodoBots data.
- **BDD-V:** OmniVLA adapts the MBRA idea to car dashboard video. Because BDD-V GPS is imprecise, sampled at 1 Hz, and car speed is far outside the small-robot action range, OmniVLA trains a custom MBRA-style model on GNM + BDD-V, applies collision loss only on GNM, constrains velocities to robot limits, and enforces a coaxial two-axle robot kinematic model.
- **Baselines:** OmniVLA compares against MBRA-pose and MBRA-image. MBRA is therefore both a data ingredient and a strong specialist baseline.

## Related

- [[gnm-general-navigation-model-drive-any]]: supplies the clean multi-robot dataset mixture that MBRA uses to ground good actions.
- [[vint-foundation-model-visual-navigation]]: shared goal-conditioned/topological-navigation lineage; MBRA also uses action chunks and visual goals but focuses on label correction. Difference: ViNT/GNM-style methods use visual goals and topological memory for long horizon navigation, while LogoNav learns a pose-conditioned local policy that repeatedly follows relative GPS/pose subgoals without explicit visual graph search.
- [[lelan-learning-language-conditioned-navigation-policy]]: MBRA evaluates reannotation on YouTube videos listed by LeLaN, while LeLaN uses foundation models for language/object/action annotations.
- [[hirose-et-al-2025-omnivla]]: reuses MBRA labels and adapts MBRA for BDD-V.
- [[model-based-reannotation]] (concept)
