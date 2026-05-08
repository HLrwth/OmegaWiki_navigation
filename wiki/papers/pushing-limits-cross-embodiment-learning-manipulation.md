---
title: "Pushing the Limits of Cross-Embodiment Learning for Manipulation and Navigation"
slug: "pushing-limits-cross-embodiment-learning-manipulation"
arxiv: "2402.19432"
venue: "RSS"
year: 2024
tags: [cross-embodiment, manipulation, navigation, foundation-model, goal-conditioned, transfer-learning]
importance: 3
date_added: 2026-05-01
source_type: tex
s2_id: "7a7b63b1a9bb8055fa9acda769a6a9cf885b5c3f"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 82
keywords: [cross-embodiment, manipulation, navigation co-training, 18 datasets, mobile manipulator, zero-shot transfer]
domain: Robotics
code_url: "https://extreme-cross-embodiment.github.io"
cited_by: []
---

## Problem

Large robot datasets increasingly pool demonstrations across many robots, but most prior cross-embodiment work stays within relatively similar robot families: e.g., multiple arms with parallel-jaw grippers, or multiple navigation platforms. This paper asks a more aggressive question: **how heterogeneous can the embodiments be before transfer breaks?**

The paper studies the extreme case of mixing **manipulation, navigation, and driving** data in one goal-conditioned imitation policy. The central question is not simply whether a large policy can fit many datasets, but whether data from one domain provides positive transfer to another:

- Can navigation data improve manipulation?
- Can manipulation data improve navigation?
- What kinds of navigation data help manipulation most?
- Can a policy trained from separate manipulation and navigation data control a **novel mobile manipulator** zero-shot?

The motivation is that navigation and manipulation look different at the hardware/action level, but share egocentric goal-reaching structure: both require collision awareness, geometry, visual servoing, and estimating how the current view relates to a goal view.

## Key idea

Train one **goal-conditioned cross-embodiment policy** over manipulation, navigation, and driving datasets by projecting them into a shared visual goal-reaching format.

The unifying trick is to align actions by their **effect in the egocentric camera frame**. For example, in wrist-camera manipulation and front-camera navigation, moving "left" relative to the image can induce a similar image transformation even though one robot is a manipulator and the other is a mobile base. The paper calls this a local equivariance between manipulation and navigation observations.

The policy is trained to take observation history and a goal image, then output future actions. Navigation actions are converted into a 7D manipulation-compatible action vector, while manipulation actions are normalized and coordinate-aligned across datasets. This lets one diffusion-policy model consume:

- OXE manipulation datasets plus the authors' small in-domain manipulation dataset
- GNM navigation data
- SACSoN navigation data
- BDD100K driving data

The headline result: co-training manipulation with navigation/driving improves manipulation by about **20 percentage points**, while adding manipulation to navigation improves navigation by **5-7 percentage points** on average. The paper also demonstrates a zero-shot Mobile ALOHA egg navigation/pick/place task with **50% success**, despite no Mobile ALOHA training data.

## Method

### Task formulation

The common interface is goal-conditioned imitation learning:

```
pi(a | o, o_g)
```

where `o` is the current visual observation/history and `o_g` is a goal image. Manipulation and navigation are both framed as reaching a visually specified goal from observations.

For navigation, the policy also predicts a temporal distance function used with a topological map, following the GNM/ViNG navigation stack. At evaluation, a robot records a topological map at 4 Hz, estimates temporal distance from the current observation to map images, selects a reachable subgoal that progresses toward the final goal, then tracks the policy's waypoint output.

### Unified action representation

The hard part is that action spaces are not naturally shared:

- manipulation datasets may use delta Cartesian actions, rotations, gripper commands, or different coordinate conventions;
- navigation datasets use egocentric waypoints/heading;
- driving datasets have their own scale and control semantics.

The paper uses a normalized, embodiment-specific action direction. First, each dataset's actions are normalized to lie in `[-1, 1]`, avoiding unstable loss scales across embodiments. Then action coordinate frames are manually aligned so that action dimensions correspond to similar image transformations.

For manipulation, the action is 7D:

```
0-2: delta Cartesian action
3-5: delta rotation
6: gripper open/close
```

For navigation, the paper computes egocentric waypoints from the next 5 future states using position `(x, y)` and yaw. The yaw is used **before** the shared-action mapping: the current pose is subtracted from future poses, then the resulting displacement vectors are rotated by the current yaw to produce egocentric 2D waypoints. After that step, the navigation action `a` is already a 2D egocentric waypoint; yaw is not retained as a separate predicted action.

These 2D waypoints are then embedded into the 7D manipulation-style action vector:

```
navigation action a -> (0, a[1], -a[0], 0, 0, 0, 0)
```

The mapping is a manual coordinate-alignment heuristic, not a literal SE(3) camera transform. The paper states that navigation forward is the `+y` axis of the navigation waypoint, navigation left is `+x`, and the wrist-camera manipulation setup points downward/toward the gripper. Thus navigation `+y` and `+x` are placed into the manipulation translation slots whose signs best match the induced image motion. Rotation dimensions and gripper are set to zero for navigation data.

### Dataset mixture

The main training mixture contains manipulation, navigation, and driving data:

| Component | Details |
|---|---|
| Authors' data | 400 trajectories over 8 hours from WidowX250S and ViperX300S via VR teleoperation |
| OXE manipulation | Bridge, Fractal, Taco Play, Jaco Play, Roboturk, NYU Door Opening, Viola, Berkeley Autolab UR5, Toto |
| GNM navigation | Go Stanford, SCAND-S/J, RECON, Cory Hall, Seattle, TartanDrive |
| Additional navigation/driving | SACSoN and BDD100K |

The appendix data split is roughly 50% navigation and 50% manipulation. In the listed mixture, GNM contributes 46.3%, BDD100K 10%, and the remaining share comes from the manipulation datasets. The authors upweight navigation so that one domain does not dominate the other merely by dataset size.

### Architecture

The model combines ideas from large-scale manipulation policies and navigation policies:

- observation-history encoder: EfficientNet-B5
- current/goal image encoder: separate EfficientNet-B5 on channel-concatenated current and goal observations
- transformer backbone over the visual embeddings
- diffusion-policy action head
- MLP temporal-distance head

The action prediction is reshaped as `(batch, n, 7)`, where `n` is the number of future actions predicted. The distance prediction is `(batch, 1)`. The distance head is used for navigation/topological localization, not for manipulation control, but distance-to-goal is still a well-defined auxiliary task for goal-conditioned learning.

The objective is:

```
L = L_diffusion + lambda * L_distance
```

with `lambda = 0.001`, chosen so the distance head learns without interfering with the action loss. Goal images are sampled uniformly 20-40 timesteps into the future, giving local goals where the direction from current to goal is meaningful.

### Training details

The appendix reports:

- batch size: 256
- learning rate: `1e-4`
- cosine learning-rate scheduler
- transformer: 8 attention heads, 8 layers, hidden dimension 2048
- diffusion iterations: 10
- diffusion U-Net dims: 128, 256, 512, 1024
- training cost: roughly 48 GPU-hours on one 48GB GPU

The paper also reports scaling experiments from 27M to 186M parameters and finds clear positive correlation between model capacity and success.

## Results

### Evaluation embodiments and tasks

The paper evaluates on:

- **WidowX250S** arm with wrist camera
- **LoCoBot** indoor mobile robot
- **Clearpath Jackal** mobile robot
- **DJI Tello** quadrotor
- **Unitree Go1** quadruped
- **Mobile ALOHA** mobile manipulator

Manipulation tasks:

1. Two-object reaching
2. Cluttered grasp
3. Novel cluttered grasp with held-out objects
4. Toy kitchen
5. Shelf manipulation

Navigation tasks:

1. Office hallway / lobby
2. Office kitchen

### Can one policy fit manipulation and navigation?

The same goal-conditioned checkpoint reaches:

- **71% average success** over 5 manipulation tasks
- **80% average success** on 2 navigation tasks across 4 embodiments

This is the paper's basic "fit" result: the model can infer from the current/goal observations which action dimensions matter. For example, when given mobile-manipulator/navigation observations, it outputs nonzero waypoint-like dimensions and near-zero values in the irrelevant manipulation dimensions.

### Navigation helps manipulation

Appendix Table "Manipulation Evaluations" gives the clearest numbers:

| Dataset mix | Two-object | Cluttered | Novel cluttered | Toy kitchen | Shelf |
|---|---:|---:|---:|---:|---:|
| GNM + Driving + Manip | 80% | 80% | 50% | 80% | 65% |
| GNM + Manip | 80% | 75% | 50% | 65% | 50% |
| Manip-only | 70% | 65% | 20% | 70% | 30% |

The full navigation/driving/manipulation mixture averages **71%**, while manipulation-only averages **51%**. The biggest gains are on **Novel Cluttered Grasp** and **Shelf Manipulation**, which require relative spatial reasoning and collision avoidance in new layouts.

The authors' interpretation is that **navigation data regularizes the model's representations toward** goal-relative geometry: where am I relative to the target view, how far is the target, and what direction should I move without collision?

### Manipulation helps navigation, but more weakly

Navigation transfer is positive but smaller. In the main text, policies with manipulation data improve navigation by **5-7 percentage points** on average over navigation-only. The authors also explicitly caution that this gain is not large and could partly reflect evaluation variance.

The robot-specific observations are mixed:

- `GNM + Driving + Manip` improves over GNM-only by 12% on Jackal, 7% on LoCoBot, and 1% on Unitree Go1.
- `GNM + Manip` improves over GNM-only by 7%, 15%, and 17% respectively.
- On DJI Tello, `GNM + Driving + Manip` and GNM-only both reach 95% success.

So the strong claim is asymmetric: **navigation clearly helps manipulation more than manipulation helps navigation** in these experiments.

### Goal conditioning is essential for transfer

The paper tests whether navigation helps manipulation without goal conditioning. In the novel cluttered grasp task:

| Policy | Goal-conditioned | Unconditioned |
|---|---:|---:|
| GNM + Manip | 55% | 45% |
| Manip-only | 20% | 40% |

The gap between co-training and manipulation-only is **35 percentage points** with goal conditioning but only **5 percentage points** without it. This supports the paper's core mechanism: transfer is not just generic visual pretraining; it depends on learning a goal-relative representation.

### What navigation data helps?

Not all navigation data transfers equally to manipulation. The GNM-data ablation finds:

- indoor navigation data such as **SACSoN** and **Go Stanford** improves manipulation most;
- sidewalk-style navigation also helps;
- trail/off-road datasets such as **TartanDrive** and **Seattle** do not provide positive transfer.

The paper hypothesizes that indoor navigation has sharper angles and clearer object boundaries, making it more relevant to tabletop manipulation geometry than forest/off-road trajectories.

### Representation evidence

The authors compute canonical correlation / linear correlation between transformer features and temporal distance from current state to goal. Co-trained policies have higher `R^2` with temporal distance than manipulation-only policies on cluttered, novel cluttered, and shelf tasks. The ratios are small but consistent:

- performance ratios: 1.230, 2.75, 1.14
- `R^2` ratios: 1.011, 1.061, 1.049

This is weak-but-targeted evidence that navigation data improves goal-relative distance information in the representation.

### Zero-shot Mobile ALOHA

For the Mobile ALOHA experiment, the robot must approach a table, pick up an egg, and place it on a plate. The policy has no Mobile ALOHA training data and the table/egg are not in training.

The system runs the policy twice:

1. once from the base navigation camera;
2. once from the wrist camera.

It thresholds the action magnitude to decide when to hand control from navigation to manipulation. The resulting policy achieves **50% success** on the Egg Nav/Pick/Place task.

The failures are informative: small base-position errors create large changes in arm pose relative to the scene, so the system fails when the base does not position the arm favorably before manipulation.

This is zero-shot with respect to the **Mobile ALOHA embodiment** and the specific egg/table objects, but not zero-shot manipulation in the sense of training without manipulation-domain data. The checkpoint is trained jointly on the `Manip` mixture from the start: OXE manipulation datasets plus the authors' WidowX/ViperX demonstrations. The paper does not describe a separate post-training fine-tuning stage for those demos; rather, they are part of the co-training data mixture. The authors separately say those in-domain manipulation demonstrations were needed to obtain nonzero success on their static manipulation evaluation embodiments and control schemes.

### Scaling and architecture observations

The appendix reports model-capacity scaling:

- 27M parameters: 33% manipulation average, 44% navigation average
- 186M parameters: 68% manipulation average, 55% navigation average

The paper also tests RT-1-style discretized action bins and finds poor performance below 100M parameters; navigation results are omitted because they are flat and cause many collisions. This supports the choice of a diffusion action head for the heterogeneous action mixture.

## Limitations

- **No variable-DoF control**: the unified 7D action abstraction cannot directly handle systems with arbitrary degrees of freedom such as multi-fingered hands. Even for quadrupeds, the policy controls heading-level motion, not individual joints.
- **Goal-image only**: all tasks are specified by goal images. The paper explicitly notes that language or other task modalities may be more useful for humans.
- **Manual action-coordinate alignment**: the method depends on dataset-specific action normalization/sign/dimension alignment. The authors manually inspect observation-action-next-observation pairs to align action semantics.
- **Manipulation transfer is not fully data-free**: the Mobile ALOHA result is zero-shot to a new mobile-manipulator embodiment, but the checkpoint is jointly trained with manipulation-domain data, including the authors' WidowX/ViperX demonstrations. This is co-training data, not a later fine-tuning step. The paper explicitly says they needed their own manipulation data to ensure nonzero success on their manipulation embodiments/control schemes.
- **Navigation-to-manipulation transfer is stronger than the reverse**: manipulation improves navigation only modestly, and the authors caution the 5-7 point navigation gain may partly reflect run variance.
- **Mobile manipulator composition is heuristic**: Mobile ALOHA uses two policy calls and an action-magnitude threshold to switch from base to arm; it is not an integrated whole-body controller.

## Open questions

- Can the action-coordinate alignment be learned automatically from data rather than manually specified?
- Would language-conditioned goals preserve the navigation-to-manipulation transfer effect, or is the effect specific to goal images?
- Can a unified policy control different degrees of freedom directly instead of mapping everything into a fixed 7D action space?
- Does mobile manipulation improve more if the training set contains actual mobile-manipulation trajectories rather than separate static manipulation and navigation data?
- Which property of indoor navigation data matters most for manipulation transfer: object boundaries, sharper turns, clutter, or goal-relative geometry?

## My take

This is the clean next step after [[gnm-general-navigation-model-drive-any]] and [[vint-foundation-model-visual-navigation]] if the question is "how far can cross-embodiment data sharing go?" GNM showed heterogeneous navigation data helps navigation. This paper asks whether navigation data is useful even outside navigation.

The key result is asymmetric and important: **navigation helps manipulation substantially**, especially for tasks requiring goal-relative spatial reasoning, while manipulation helps navigation only modestly. That suggests navigation data may serve as a cheap source of egocentric geometric supervision for general robot policies.

For the Levine-lab lineage, the conceptual bridge is: ViNG/GNM/ViNT learn image-goal navigation by predicting goal-relative motion and distance; this paper repurposes that same goal-relative geometry as a useful inductive bias for wrist-camera manipulation.

## Related

- [[gnm-general-navigation-model-drive-any]] — extends GNM's heterogeneous navigation-data recipe beyond navigation. Connection: the paper explicitly uses GNM navigation datasets and cites GNM as a large-scale navigation policy/dataset source. Difference: GNM trains an image-goal policy across navigation embodiments only, while this paper aligns navigation, driving, and manipulation actions into a shared 7D goal-conditioned policy and tests cross-domain transfer.
- [[vint-foundation-model-visual-navigation]] — related foundation-model lineage rather than the main data source. Connection: the paper cites ViNT among large goal-conditioned robot/navigation policies and shares the idea of history-conditioned visual goal-reaching. Difference: ViNT scales navigation with a Transformer, downstream adaptation, and diffusion subgoals; this paper uses a diffusion action head to study whether navigation and manipulation data transfer across radically different embodiments.
- [[vision-language-navigation]]

## Claims

- supports: [[cross-embodiment-navigation-foundation-model-feasible]] ([claim page](../claims/cross-embodiment-navigation-foundation-model-feasible.md))
