---
title: "GNM: A General Navigation Model to Drive Any Robot"
slug: "gnm-general-navigation-model-drive-any"
arxiv: "2210.03370"
venue: "ICRA"
year: 2023
tags: [foundation-model, cross-embodiment, navigation, multi-robot, heterogeneous-data, goal-conditioned]
importance: 4
date_added: 2026-05-01
source_type: tex
s2_id: "3ac400f1ca96a7ccb5a1b7790684abcb00464871"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 226
keywords: [GNM, general navigation model, omnipolicy, cross-robot, 60 hours, 6 robots, heterogeneous datasets]
domain: Robotics
code_url: "https://sites.google.com/view/drive-any-robot"
cited_by:
  - vint-foundation-model-visual-navigation
  - embodied-navigation-foundation-model
  - pushing-limits-cross-embodiment-learning-manipulation
---

## Problem

Learning-based visual navigation is bottlenecked by robot-specific data. Prior policies usually train on one platform, one camera setup, and one environment distribution, so every lab ends up with its own small policy and its own small dataset. GNM asks whether navigation can instead follow the pretraining pattern from vision and language: aggregate heterogeneous data once, train a reusable model, then deploy it zero-shot on new platforms.

The paper focuses on **image-goal navigation** because it is a shared objective across robots without requiring GPS, semantic labels, or a simulator. A TurtleBot, Jackal, Spot, Warthog, ATV, RC car, Roomba-like robot, and quadrotor all differ in low-level controls and dynamics, but they can all be asked to reach a visual goal from egocentric RGB observations.

## Key idea

GNM is an **embodiment-agnostic image-goal omnipolicy** trained from a heterogeneous navigation dataset. The paper's central empirical claim is not a new planner or loss; it is that simple, carefully chosen abstractions make cross-robot data sharing work:

1. **Shared action abstraction** - predict normalized relative waypoints and yaw changes rather than raw robot commands.
2. **Embodiment context** - infer the target robot's viewpoint and dynamics from recent observation history instead of hand-designed robot parameters.
3. **Topological deployment** - use the learned temporal-distance head as a graph edge metric, then use Dijkstra over an observation graph for long-range image-goal navigation.

The resulting single policy is trained on over 60 hours of data from 6 robot types and deploys on 4 test platforms, including new robots with no corresponding training data and a DJI Tello quadrotor with no aerial training data.

## Method

### Dataset

The paper aggregates heterogeneous navigation datasets summarized in Table I. The abstract/prose describes **over 60 hours** of trajectories, while Table I sums the listed sources to **70 hours**. The included platforms span TurtleBot2, Clearpath Jackal, RC car, Spot, Warthog, and ATV-style vehicles, with speeds from roughly 0.2-10 m/s and environments including offices, hallways, sidewalks, suburban roads, off-road trails, and campuses.

Each trajectory provides forward-facing RGB images, commanded actions, and local odometry. The important constraint is that the robots are **structurally similar enough** for image-goal navigation: all use forward-facing monocular RGB observations, but differ in camera placement, dynamics, controller interface, turning radius, and speed.

### Shared action space

Raw action spaces are incompatible across robots: a TurtleBot expects low-level velocity commands, an ATV uses throttle/steering, and their speed ranges differ by more than an order of magnitude. GNM therefore predicts a robot-independent mid-level action:

```
{p(x, y), psi}
```

where `p(x, y)` is a sequence of relative waypoints and `psi` is yaw change. These labels come from local odometry, which is available across datasets.

The paper then normalizes the waypoint component by a robot-specific top-speed scale factor:

```
p_tilde = (1 / alpha) p
```

and also predicts normalized temporal distance `d_tilde`. At deployment, a robot-specific low-level controller unnormalizes and tracks the waypoints using an appropriate controller such as PID or MPPI. This is the key abstraction that lets one neural policy emit comparable actions for robots with very different speeds.

### Embodiment context

GNM does not use hand-coded robot descriptors such as wheelbase, radius, camera height, or maximum angular velocity. Instead, it conditions the policy on a temporal context:

```
C_t = {o_{t-k}, ..., o_{t-1}}, with k = 5
```

This sequence of recent past observations acts as an implicit embodiment summary: the model can infer camera viewpoint, speed, and turning behavior from how the visual stream changes over time. The paper compares temporal context to a static set of past observations and finds temporal context better, especially in hard environments.

The distinction is subtle:

| Context type | What the model sees | What information is available |
|---|---|---|
| Static context | a fixed set of `k` past observations from the target robot/environment | appearance, camera viewpoint, rough scene distribution |
| Temporal context | the last `k = 5` consecutive observations `{o_{t-k}, ..., o_{t-1}}` | appearance **plus** apparent motion: speed, turning behavior, camera height/mount effects, and response to recent controls |

Both context variants help compared with no context, but the temporal version keeps the observations in order. That ordering lets the network infer dynamics from visual change: a fast robot produces larger frame-to-frame displacement, a robot with a wide turning radius changes heading slowly, and a different camera mount changes the way the scene flows through the image. This is why the paper reports the biggest gain in hard LoCoBot environments, where tight passages, obstacles, and sharp turns make embodiment-specific motion limits matter.

### Architecture

GNM is a goal-conditioned CNN policy. Inputs are:

- current observation `o_t`
- temporal context `C_t`
- goal image `o_G`

All visual inputs are resized to 85 x 64 RGB. The model uses separate MobileNetV2 encoders for the current/context stream and the goal stream. Their embeddings are concatenated and passed through fully connected layers into two prediction heads:

- normalized temporal distance `d_tilde_t`
- a sequence of `tau = 5` normalized future waypoints `{p_tilde_i, psi_i}`

The architecture is deliberately simple. The paper frames GNM as evidence that heterogeneous data plus the right abstractions can produce broad transfer, rather than as a novel network architecture.

### Training

Training follows the ViNG-style image-pair construction:

- **positives**: image-goal pairs sampled from the same trajectory
- **negatives**: pairs sampled from different trajectories

The distance head is trained on both positives and negatives; the action head is trained only on positives, because cross-trajectory negatives have no valid action label. Both heads are trained jointly with supervised L2 regression. The paper reports multi-GPU training with batch sizes between 400 and 1200, Adam, and learning rate `5e-4`.

This is an important difference from [[vint-foundation-model-visual-navigation]]: GNM retains ViNG-style negatives for distance learning, while ViNT's long-horizon exploration relies on diffusion-generated feasible subgoals and trains its core goal-reaching objective on future observations from the same trajectory.

### Deployment with a topological graph

GNM is a short-horizon goal-conditioned policy by itself. For long-range navigation, the paper plugs it into the familiar topological-graph system from ViNG/SPTM-style work:

1. Build or use a topological map `M` whose nodes are robot observations, augmented with embodiment context.
2. Compute edge weights using GNM's temporal-distance estimates.
3. Associate the current observation and goal image to nodes in `M` by lowest predicted temporal distance.
4. Run Dijkstra to obtain a sequence of subgoals.
5. Query GNM on the current observation/context and the immediate subgoal.
6. Track the predicted waypoint sequence with a robot-specific low-level controller.

GNM therefore contributes the general reusable low-level policy and graph metric. It does not introduce the later ViKiNG/ViNT physical-search machinery with open-set imagined subgoals.

## Results

### Zero-shot cross-robot deployment

The paper deploys the same trained GNM policy, without robot-specific fine-tuning, on four test platforms:

| Test robot | Training-data match? | Notes |
|---|---|---|
| Vizbot | no Roomba-like robot in training | custom Roomba-inspired platform |
| DJI Tello | no quadrotor data in training | constrained to horizontal flight at 1 m height |
| Clearpath Jackal | related Jackal data exists, but camera differs | off-road and indoor tests |
| LoCoBot | no LoCoBot data; related TurtleBot2 data exists | different camera and height |

Table II reports mean success rates across these robots:

| Policy | LoCoBot | Tello | Vizbot | Jackal |
|---|---:|---:|---:|---:|
| GoStanford single-domain | 0.26 | 0.21 | 0.51 | 0.31 |
| RECON single-domain | 0.62 | 0.79 | 0.26 | 0.68 |
| GNM-Mid | **0.96** | **0.99** | **0.93** | **0.94** |

The most striking result is the Tello: GNM controls an underactuated quadrotor despite no aerial robot trajectories in training, by treating horizontal flight as visually analogous to ground navigation.

### More heterogeneous data helps

For LoCoBot, which has no direct training data, Table III shows that increasing training diversity improves indoor and outdoor navigation:

| Policy | Indoor | Outdoor easy | Outdoor moderate |
|---|---:|---:|---:|
| CoryHall | 0.22 | 0.13 | 0.29 |
| GoStanford | 0.25 | 0.16 | 0.44 |
| GoStanford + ImageNet | 0.35 | 0.35 | 0.57 |
| GNM-Small | 0.82 | 0.59 | **1.00** |
| GNM-Mid | **1.00** | 0.97 | 0.83 |
| GNM-Large | **1.00** | **1.00** | 0.83 |

The ImageNet comparison matters: task-agnostic visual pretraining helps less than sharing task-relevant navigation data across robots.

For Jackal, Table IV shows the same trend:

| Policy | Outdoor easy | Outdoor hard | Indoor |
|---|---:|---:|---:|
| GoStanford | 0.25 | 0.05 | 0.40 |
| RECON | 0.67 | 0.48 | 0.36 |
| RECON + ImageNet | 0.72 | 0.52 | 0.31 |
| GNM-Small | 0.75 | 0.52 | 0.42 |
| GNM-Mid | **1.00** | **1.00** | 0.82 |
| GNM-Large | **1.00** | **1.00** | **0.88** |

The Jackal result is subtle: a RECON-trained single-domain policy is strong outdoors but weak indoors, while GNM generalizes across both because it has seen more varied task-relevant environments.

### Design ablations

Table V isolates the design choices on a held-out LoCoBot:

| Action space | Easy | Moderate |
|---|---:|---:|
| Velocities | 0.73 | 0.54 |
| Waypoints | 0.42 | 0.26 |
| Normalized waypoints | **1.00** | **0.95** |

| Architecture | Easy | Moderate |
|---|---:|---:|
| Stacked observation/goal | 0.52 | 0.72 |
| Siamese | 0.73 | 0.26 |
| Conditioned architecture | **1.00** | **0.95** |

| Context | Easy | Moderate | Hard |
|---|---:|---:|---:|
| None | 1.00 | 0.79 | 0.36 |
| Static | 1.00 | 0.86 | 0.50 |
| Temporal | **1.00** | **0.92** | **0.70** |

These ablations support the paper's core design claim: normalized waypoint actions and temporal embodiment context are not cosmetic; they are what make heterogeneous robot data learnable.

### Robustness to degradation

GNM is also tested under actuation, sensor, and physical degradation. Figure 5 reports:

| Degradation | Single-domain policy | GNM |
|---|---:|---:|
| Steering clipped | 0.30 | **0.89** |
| Viewpoint perturbed | 0.17 | **0.81** |
| Physical damage | 0.81 | **1.00** |

The paper's interpretation is that heterogeneous training forces the policy to learn shared navigational affordances rather than overfitting to one camera placement or exact actuator response.

## Reading notes

### ViNT is the follow-up, not the predecessor

The lineage should be read as:

```
SPTM -> ViNG -> RECON -> ViKiNG -> GNM -> ViNT
```

GNM is the direct predecessor to [[vint-foundation-model-visual-navigation]] in the navigation-foundation-model thread. ViNT cites GNM as evidence that heterogeneous RGB navigation data can train a cross-embodiment policy, then expands the idea in three ways:

| GNM (ICRA 2023) | ViNT (CoRL 2023) |
|---|---|
| CNN goal-conditioned policy | Transformer foundation model |
| over 60 hours / 6 robot types | hundreds of hours / broader robot mix |
| image-goal navigation only | image goals plus downstream adaptation to new goal modalities |
| topological graph for image-goal routing | graph + diffusion subgoal proposals + long-horizon heuristics |
| proves heterogeneous robot data sharing works | turns that proof into a larger foundation-model system |

This also corrects a common confusion in the wiki: GNM is not a follow-up to ViNT. ViNT is the follow-up that scales GNM's heterogeneous-data recipe.

### GNM inherits more from ViNG than from ViKiNG

GNM's deployment stack is closest to [[ving-learning-open-world-navigation-visual]]:

- image-goal pair training with positives and cross-trajectory negatives
- learned temporal-distance head used for graph connectivity
- Dijkstra over a topological observation graph
- low-level waypoint tracking with a robot-specific controller

GNM does not use ViKiNG's geographic-hint A* search, VIB latent subgoals, or parent-pointer open set. Its novelty is the **cross-robot training abstraction**, not a new exploration planner.

### What the temporal context is doing

The temporal context `C_t` is easy to understate. It is not simply extra visual history for obstacle avoidance. In the paper's framing, it is an implicit system-identification signal: from five recent frames, the policy can infer whether the camera is high or low, whether turns are sharp or slow, and how quickly the robot's viewpoint changes. That is why temporal context beats static context in hard LoCoBot environments.

The ablation makes the point numerically. With **no context**, LoCoBot success is already 1.00 on easy environments but falls to 0.36 on hard ones. A **static context** improves hard success to 0.50, showing that robot/environment-specific appearance helps. A **temporal context** improves hard success further to 0.70 and moderate success from 0.86 to 0.92, which is the paper's evidence that motion history carries useful embodiment information beyond static appearance.

This does not mean the temporal context fully identifies the robot. The authors explicitly say it may not contain all information needed to identify the platform, but hypothesize and empirically show that it is sufficient for control in their deployment setting. The clean interpretation is: temporal context is a cheap, learned substitute for hand-engineered robot descriptors.

This is conceptually parallel to universal-policy / online-system-identification work, but implemented with no explicit robot descriptor.

### Why normalized waypoints matter

The action-space ablation is one of the strongest parts of the paper. Raw velocities and unnormalized waypoints both fail to transfer cleanly because a meter or a second means different things on a TurtleBot, Jackal, RC car, and ATV. Normalizing waypoint scale by robot top speed makes targets comparable across datasets while preserving enough structure for a downstream controller to execute them.

This is the specific mechanism behind the paper's broader "shared abstraction" claim.

## Limitations

- **Structural similarity assumption**: the paper assumes forward-facing RGB navigation with broadly ground-robot-like motion, even though it tests a horizontally constrained quadrotor. It does not solve arbitrary sensor modalities or radically different action spaces.
- **No explicit capability model**: temporal context can infer some embodiment properties, but the system does not reason about which terrain a particular robot can or cannot traverse.
- **Image-goal only**: GNM does not natively handle language, GPS, route commands, object goals, or semantic instructions.
- **Topological graph required for long-horizon tasks**: the learned policy is short-horizon; long-range behavior depends on an existing observation graph and Dijkstra-style planning.
- **Dataset still modest by foundation-model standards**: the paper reports exciting transfer from over 60 hours, but explicitly notes that larger and broader data could improve generalization.
- **Same sensor family**: all training data uses monocular RGB; the paper does not study depth, LiDAR, event cameras, or multi-camera setups.

## Open questions

- How far can temporal context go as implicit embodiment identification before explicit robot descriptors become necessary?
- Can the normalized waypoint action abstraction cover legged, aerial, and articulated robots without special cases?
- What is the right scale law for navigation data diversity: more hours, more robots, more environments, or more behaviors?
- Can GNM-style heterogeneous pretraining be combined cleanly with ViNT-style prompt tuning for language, GPS, and route commands?
- Does the cross-trajectory negative-pair distance objective remain useful once the graph is built online with generated subgoals, as in ViNT?

## My take

GNM is the hinge paper between the earlier topological-graph navigation lineage and the later navigation-foundation-model lineage. It takes ViNG/RECON-style image-goal graph navigation and shows that the policy and distance model can be trained across robots if the action space and embodiment context are chosen carefully.

Its contribution is easy to miss because the architecture is intentionally plain. The important result is empirical: task-relevant heterogeneous robot data beats single-domain policies and beats ImageNet-style generic visual pretraining for this navigation setting. ViNT then scales this exact lesson with a higher-capacity Transformer, more data, prompt-style adaptation, and diffusion-based long-horizon exploration.

## Related

- [[vint-foundation-model-visual-navigation]] — direct follow-up in the foundation-model lineage; ViNT scales GNM's heterogeneous-data recipe with a Transformer architecture, larger data, downstream adaptation, and diffusion subgoal proposals
- [[ving-learning-open-world-navigation-visual]] — GNM inherits the image-goal + temporal-distance + topological-graph deployment recipe from ViNG-style navigation
- [[rapid-exploration-open-world-navigation-latent]] — earlier same-lab work using learned goal-reaching models inside topological navigation; GNM reuses this family of graph-and-policy systems but focuses on cross-robot training
- [[embodied-navigation-foundation-model]]
- [[vision-language-navigation]]

## Claims

- supports: [[navigation-foundation-models-outperform-specialist-models]]
