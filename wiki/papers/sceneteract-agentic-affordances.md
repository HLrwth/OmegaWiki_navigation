---
slug: sceneteract-agentic-affordances
title: "SceneTeract: Agentic Affordances"
arxiv_id: 2603.29798
s2_id:
year: 2026
venue: arXiv
importance: 1
status: landmark
maturity: 3
tags: [affordance, embodied-ai, 3d-scenes, vlm, geometric-verification, accessibility]
key_concepts: [agent-aware-affordance-verification]
related_papers: [conceptgraphs-open-vocabulary-3d-scene-graphs]
cited_by: []
---

# SceneTeract: Agentic Affordances

## Problem

SceneTeract studies whether a 3D scene actually supports an embodied activity for a specific agent. The paper argues that current scene evaluation focuses too much on visual plausibility and semantic alignment, while missing functional failures such as blocked doorways, unreachable objects, insufficient clearance, or layouts that are inaccessible for a wheelchair user.

The central claim is that affordance is relational: a scene may be functional for an adult walking agent but infeasible for a child or wheelchair user.

## Key idea

SceneTeract is a grounded verification engine. It uses a VLM for semantic task decomposition, then verifies each atomic action with explicit 3D geometric checks under an agent profile.

The design deliberately separates "what should be done" from "can this body physically do it here?"

## Method

SceneTeract takes a triplet:

```
<target activity, agent profile, 3D scene>
```

The agent profile includes clearance width, eye height, arm height, arm reach radius, and locomotion mode such as walk or wheel.

The VLM planner decomposes a high-level activity into atomic action-object tuples, such as `Open(cabinet_01)` or `SitOn(couch)`. Atomic actions are grouped into four families:

- Mobility: `NavigateTo`, `SitOn`, `LieOn`
- Contact: `Toggle`, `PickUpFrom`, `ReleaseOn`
- Handling: `Open`, `Close`, `PutIn`, `TakeOutOf`
- Perception: `LookAt`

Each action family maps to ordered boolean geometric checks:

- navigability,
- reachability,
- interactability,
- clearance,
- visibility.

For example, handling actions require navigation, reach, interactability, and clearance. The verifier produces a step-level diagnostic report rather than a single feasibility label.

The paper also uses SceneTeract as a reward engine for GRPO post-training: VLM completions are rewarded when their final feasibility judgment matches the geometric verifier label.

## Results

The implementation evaluates 1,132 3D-FRONT living/dining room scenes populated with 3D-FUTURE assets. The semantic planner is Gemini 3 Flash Preview; functional parts use Molmo plus SAM; geometric checks use libigl and Trimesh.

### Human alignment

In a perceptual study over 100 execution traces, the VLM planner reaches 97.0% logical soundness. The geometric grounding engine agrees with human judgment on 91.0% of overall outcomes and 96.3% across 454 individual verification steps. Diagnostic reports are rated 4.30/5 for usefulness.

### 3D scene functionality

Across 3,396 scene-task-agent verifications, 3D-FRONT has substantial functional gaps:

| Agent profile | Task success |
|---|---:|
| Adult | 59.0% |
| Child | 66.0% |
| Wheelchair user | 42.5% |

The wheelchair profile is especially limited by navigability and reachability. Visibility is high for all profiles, but clearance is weak, suggesting many visually plausible scenes are too cluttered for robust interaction.

### VLM functional reasoning

When VLMs judge complex tasks directly, most show high false-positive rates and weak MCC, meaning they often hallucinate feasibility. Decomposing tasks into atomic actions improves grounding for many models. Gemini 3 Flash Preview improves from 62.1 task accuracy / 0.144 MCC in direct mode to 69.9 / 0.390 in decomposed mode.

GRPO post-training of Qwen3-VL-4B using SceneTeract rewards improves decomposed performance: action accuracy rises from 70.4 to 75.3, task accuracy from 61.4 to 69.2, false positives drop from 22.8 to 14.1, and MCC rises from 0.172 to 0.364.

## Limitations

The current verifier primarily handles static scene states. It does not yet model dynamic interactions, environment updates, or closed-loop execution over time.

The method also requires nontrivial 3D engineering: scene preprocessing, calibrated geometry checks, functional-part segmentation, and simulator/mesh tooling. It is a verification engine rather than an end-to-end robot policy.

## Open questions

- Can SceneTeract become a closed-loop critic for 3D scene generation, where failed checks trigger layout repair?
- How should dynamic actions like moving furniture or opening articulated objects be represented?
- Can affordance verification be integrated with navigation planning rather than used only as an offline evaluator?

## My take

SceneTeract is a nice corrective to visually pretty but unusable 3D scenes. It makes "can an embodied agent actually do this?" a measurable property.

For this wiki, the important conceptual connection is to scene-graph and VLM reasoning work: symbolic or visual semantics are not enough. Physical feasibility needs explicit geometry and embodiment constraints.

## Related

- [[conceptgraphs-open-vocabulary-3d-scene-graphs]]: ConceptGraphs gives object-centric open-vocabulary structure for planning; SceneTeract adds embodiment-aware geometric verification of whether planned interactions are feasible.
