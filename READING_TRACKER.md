---
title: "Reading Plan: All VLN Papers"
type: reading-plan
date_created: 2026-05-02
total_papers: 117
---

# VLN Reading Plan

**117 papers** grouped by research topic, ordered by citation count within each topic.
Start Phase 0 & 1 before anything else. Then tackle Phase 2 one topic at a time, starting with your research focus.

## Time Estimate

| Priority | Papers | Per paper | Total |
|----------|--------|-----------|-------|
| ★★★★★ Seminal       | 2   | 20 min | 40 min |
| ★★★★  High-impact   | 19  | 20 min | 6h 20m |
| ★★★   Core          | 62  | 12 min | 12h 24m |
| ★★☆   Background    | 34  | 5 min  | 2h 50m |
| **Total**           | **117** | | **~22h 14m** |

> **Citation threshold for high-impact (★★★★)**: ≥100 citations, with lineage-critical exceptions.
> **Your priority order for Phase 2**: Scene Graphs → Foundation Models → LLM Reasoning → Zero-Shot.

---

## Phase 0 — Seminal Works (read first, ~40 min)

The field's two highest-impact papers. Read these before anything else.

- [x] **Do As I Can, Not As I Say: Grounding Language in Robotic Affordances** (2022, CoRL) ★★★★★ · 3k citations
  `wiki/papers/say-grounding-language-robotic-affordances.md`
- [x] **ViNT: A Foundation Model for Visual Navigation** (2023, CoRL) ★★★★★ · 290 citations
  `wiki/papers/vint-foundation-model-visual-navigation.md`

---

## Phase 1 — High-Impact Papers (19 papers, ≥100 citations, ~6h 20m)

These are the high-impact or lineage-critical papers to read before the topic deep dives.

### Foundation Models & VLA
- [ ] **Navigation World Models** (2025, CVPR) ★★★★☆ · 203 citations
  `wiki/papers/navigation-world-models.md`
- [x] **GNM: A General Navigation Model to Drive Any Robot** (2023, ICRA) ★★★★☆ · 225 citations
  `wiki/papers/gnm-general-navigation-model-drive-any.md`

### Scene Graphs & Spatial Memory
- [ ] **Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation** (2024, RSS) ★★★★☆ · 219 citations
  `wiki/papers/hierarchical-open-vocabulary-3d-scene-graphs.md`
- [ ] **SG-Nav: Online 3D Scene Graph Prompting for LLM-based Zero-shot Object Navigation** (2024, NeurIPS) ★★★★☆ · 118 citations
  `wiki/papers/sg-nav-online-3d-scene-graph.md`
- [ ] **ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning** (2024, ICRA) ★★★★☆ · 396 citations
  `wiki/papers/conceptgraphs-open-vocabulary-3d-scene-graphs.md`
- [ ] **SayPlan: Grounding Large Language Models using 3D Scene Graphs for Scalable Robot Task Planning** (2023, CoRL) ★★★★☆ · 408 citations
  `wiki/papers/sayplan-grounding-large-language-models-using.md`

### LLM Planning & Reasoning
- [ ] **NavGPT: Explicit Reasoning in Vision-and-Language Navigation with Large Language Models** (2024, AAAI) ★★★★☆ · 355 citations
  `wiki/papers/navgpt-explicit-reasoning-vision-language-navigation.md`
- [ ] **LM-Nav: Robotic Navigation with Large Pre-Trained Models of Language, Vision, and Action** (2022, CoRL) ★★★★☆ · 677 citations
  `wiki/papers/lm-nav-robotic-navigation-large-pre.md`

### Zero-Shot & Open-Vocabulary
- [ ] **CoWs on Pasture: Baselines and Benchmarks for Language-Driven Zero-Shot Object Navigation** (2023, CVPR) ★★★★☆ · 282 citations
  `wiki/papers/cows-pasture-baselines-benchmarks-language-driven.md`
- [ ] **VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation** (2024, ICRA) ★★★★☆
  `wiki/papers/vlfm-vision-language-frontier-maps-zero.md`

### Attention & History-Based VLN
- [ ] **History Aware Multimodal Transformer for Vision-and-Language Navigation** (2021, NeurIPS) ★★★★☆ · 355 citations
  `wiki/papers/history-aware-multimodal-transformer-vision-language.md`
- [ ] **Object Goal Navigation using Goal-Oriented Semantic Exploration** (2020, NeurIPS) ★★★★☆ · 709 citations
  `wiki/papers/object-goal-navigation-using-goal-oriented.md`
- [ ] **Visual Language Maps for Robot Navigation** (2023, ICRA) ★★★★☆ · 563 citations
  `wiki/papers/visual-language-maps-robot-navigation.md`
- [ ] **Visual Language Maps for Robot Navigation** (2023, ICRA) ★★★★☆
  `wiki/papers/vlmaps-visual-language-maps-robot.md`

### Topological & Map-Based Navigation
- [ ] **Think Global, Act Local: Dual-scale Graph Transformer for Vision-and-Language Navigation** (2022, CVPR) ★★★★☆ · 243 citations
  `wiki/papers/think-global-act-local-dual-scale.md`
- [x] **Semi-parametric Topological Memory for Navigation** (2018, ICLR) ★★★★☆ · 421 citations
  `wiki/papers/semi-parametric-topological-memory-navigation.md`
  *SPTM: non-metric graph + reachability network — direct precursor to LM-Nav, ViNT, GNM. Foundational paper for topological navigation.*
- [x] **ViNG: Learning Open-World Navigation with Visual Goals** (2021, ICRA) ★★★★☆ · 127 citations
  `wiki/papers/ving-learning-open-world-navigation-visual.md`
  *Operationalizes SPTM for real outdoor robots from offline data. Three engineering insights — negative mining, graph pruning, decoupled traversability/pose models — that the entire ViNT lineage rests on.*
- [x] **RECON: Rapid Exploration for Open-World Navigation with Latent Goal Models** (2021, CoRL) ★★★★☆ · 132 citations
  `wiki/papers/rapid-exploration-open-world-navigation-latent.md`
  *Adds VIB latent-goal sampler on top of ViNG's framework, enabling exploration in unseen environments. AssociateToVertex introduces image-based localization for graph reuse.*
- [x] **ViKiNG: Vision-Based Kilometer-Scale Navigation with Geographic Hints** (2022, RSS) ★★★★☆ · 97 citations
  `wiki/papers/viking-vision-based-kilometer-scale-navigation.md`
  *Introduces ViKiNG-A* — physical A* search with geographic-hint heuristic (GPS/satellite/roadmap). The exact algorithm ViNT inherits in Section 4. Read this before re-reading ViNT Section 4.*

---

## Phase 2 — Topic Deep Dives (62 papers, ~12h 24m)

Work one topic at a time. **Start with Scene Graphs and Foundation Models** — most relevant to your research.

### Foundation Models & VLA (11 papers, ~2h12m)
*Pre-trained navigation models that generalize across robots and environments*

- [x] **OmniVLA: An Omni-Modal Vision-Language-Action Model for Robot Navigation** (2025, ICRA) ★★★☆☆
  `wiki/papers/hirose-et-al-2025-omnivla.md`
- [ ] **NoMaD: Goal Masked Diffusion Policies for Navigation and Exploration** (2024, ICRA) ★★★★☆
  `wiki/papers/nomad-goal-masked-diffusion-policies-navigation.md`
- [x] **Learning to Drive Anywhere with Model-Based Reannotation** (2025, IEEE RA-L) ★★★★☆
  `wiki/papers/learning-drive-anywhere-model-based-reannotation.md`
- [ ] **LeLaN: Learning A Language-Conditioned Navigation Policy from In-the-Wild Videos** (2024, CoRL) ★★★★☆
  `wiki/papers/lelan-learning-language-conditioned-navigation-policy.md`
- [ ] **CityWalker: Learning Embodied Urban Navigation from Web-Scale Videos** (2025, CVPR) ★★★★☆
  `wiki/papers/citywalker-learning-embodied-urban-navigation-web.md`
- [ ] **Embodied Navigation Foundation Model (NavFoM)** (2025, ICLR) ★★★☆☆
  `wiki/papers/embodied-navigation-foundation-model.md`
- [ ] **Uni-NaVid: A Video-based Vision-Language-Action Model for Unifying Embodied Navigation Tasks** (2025, IEEE T-ITS) ★★★☆☆
  `wiki/papers/uni-navid-video-based-vision-language.md`
- [ ] **AsyncVLA: An Asynchronous VLA for Fast and Robust Navigation on the Edge** (2026, arXiv) ★★★☆☆
  `wiki/papers/hirose-et-al-2026-asyncvla.md`
- [x] **Pushing the Limits of Cross-Embodiment Learning for Manipulation and Navigation** (2024, RSS) ★★★☆☆
  `wiki/papers/pushing-limits-cross-embodiment-learning-manipulation.md`
- [ ] **Vision-and-Language Navigation Today and Tomorrow: A Survey in the Era of Foundation Models** (2024, TMLR) ★★★☆☆
  `wiki/papers/vision-language-navigation-today-tomorrow-survey.md`
- [ ] **VLingNav: Embodied Navigation with Adaptive Reasoning and Visual-Assisted Linguistic Memory** (2026, arXiv) ★★★☆☆
  `wiki/papers/vlingnav-embodied-navigation-adaptive-reasoning-visual.md`

### Scene Graphs & Spatial Memory (21 papers, ~4h12m)
*Structured 3D representations as queryable memory — your core research area*

- [ ] **Semantic and Geometric Modeling with Neural Message Passing in 3D Scene Graphs for Hierarchical Mechanical Search** (2021, ICRA) ★★★☆☆
  `wiki/papers/kurenkov-et-al-2021-semantic.md`
- [ ] **FSR-VLN: Fast and Slow Reasoning for Vision-Language Navigation with Hierarchical Multi-modal Scene Graph** (2025, IROS) ★★★☆☆
  `wiki/papers/fsr-vln-fast-slow-reasoning-vision.md`
- [ ] **UniGoal: Towards Universal Zero-shot Goal-oriented Navigation** (2025, CVPR) ★★★☆☆
  `wiki/papers/unigoal-towards-universal-zero-shot-goal.md`
- [ ] **GRID: Scene-Graph-based Instruction-driven Robotic Task Planning** (2024, NeurIPS) ★★★☆☆
  `wiki/papers/grid-scene-graph-based-instruction-driven.md`
- [ ] **Learning to Reason over Scene Graphs: A Case Study of Finetuning GPT-2 into a Robot Language Model for Grounded Task Planning** (2023, Frontiers in Robotics and AI) ★★★☆☆
  `wiki/papers/learning-reason-over-scene-graphs-case.md`
- [ ] **RP-SG: Relation Prediction in 3D Scene Graphs for Unobserved Objects Localization** (2024, IEEE Robotics and Automation Letters) ★★★☆☆
  `wiki/papers/ying-et-al-2024-rp.md`
- [ ] **Dynamic Open-Vocabulary 3D Scene Graphs for Long-Term Language-Guided Mobile Manipulation** (2025, IEEE RA-L) ★★★☆☆
  `wiki/papers/dynamic-open-vocabulary-3d-scene-graphs.md`
- [ ] **VL-Nav: A Neuro-Symbolic Approach for Reasoning-based Vision-Language Navigation** (2026, arXiv) ★★★☆☆
  `wiki/papers/vl-nav-neuro-symbolic-approach-reasoning.md`
- [ ] **How To Not Train Your Dragon: Training-free Embodied Object Goal Navigation with Semantic Frontiers** (2023, CoRL) ★★★☆☆
  `wiki/papers/how-not-train-dragon-training-free.md`
- [ ] **TASKOGRAPHY: Evaluating robot task planning over large 3D scene graphs** (2022, CoRL) ★★★☆☆
  `wiki/papers/taskography-evaluating-robot-task-planning-over.md`
- [ ] **RAG-3DSG: Enhancing 3D Scene Graphs with Re-Shot Guided Retrieval-Augmented Generation** (2026, ECCV) ★★★☆☆
  `wiki/papers/rag-3dsg-enhancing-3d-scene-graphs.md`
- [ ] **SayNav: Grounding Large Language Models for Dynamic Planning to Navigation in New Environments** (2024, AAAI) ★★★☆☆
  `wiki/papers/saynav-grounding-large-language-models-dynamic.md`
- [ ] **Language-Grounded Dynamic Scene Graphs for Interactive Object Search with Mobile Manipulation** (2024, IEEE RA-L) ★★★☆☆
  `wiki/papers/language-grounded-dynamic-scene-graphs-mobile.md`
- [ ] **Task-Driven Graph Attention for Hierarchical Relational Object Navigation** (2023, ICRA) ★★★☆☆
  `wiki/papers/task-driven-graph-attention-hierarchical-relational.md`
- [ ] **VLM-Loc: Localization in Point Cloud Maps via Vision-Language Models** (2026, CVPR) ★★★☆☆
  `wiki/papers/vlm-loc-localization-point-cloud-maps.md`
- [ ] **Modeling Dynamic Environments with Scene Graph Memory** (2023, ICML) ★★★☆☆ · 20 citations
  `wiki/papers/modeling-dynamic-environments-scene-graph.md`
- [ ] **DyNaVLM: Zero-Shot Vision-Language Navigation System with Dynamic Viewpoints and Self-Refining Graph** (2025, ICRA) ★★★☆☆
  `wiki/papers/dynavlm-zero-shot-vision-language-navigation.md`
- [ ] **Hierarchical Representations and Explicit Memory: Learning Effective Navigation Policies on 3D Scene Graphs** (2022, IROS) ★★★☆☆
  `wiki/papers/hierarchical-representations-explicit-memory-learning-effective.md`
- [ ] **CausalNav: A Long-term Embodied Navigation System for Autonomous Mobile Robots in Dynamic Outdoor Scenarios** (2026, IEEE RA-L) ★★★☆☆
  `wiki/papers/causalnav-long-term-embodied-navigation-system.md`
- [ ] **How To Not Train Your Dragon: Training-free Embodied Object Goal Navigation with Semantic Frontiers** (2023, RAL) ★★★☆☆
  `wiki/papers/how-train-your-dragon-training-free.md`
- [ ] **Describe Anything, Anywhere, at Any Moment (DAAAM)** (2025, CVPR) ★★★☆☆
  `wiki/papers/describe-anything-anywhere-any-moment.md`

### LLM Planning & Reasoning (10 papers, ~2h00m)
*Using LLMs for high-level planning, instruction grounding, and chain-of-thought navigation*

- [ ] **LLM-A*: Large Language Model Enhanced Incremental Heuristic Search on Path Planning** (2025, EMNLP) ★★★☆☆
  `wiki/papers/llm-a-star-large-language-model-path.md`
- [ ] **Co-NavGPT: Multi-Robot Cooperative Visual Semantic Navigation Using Vision Language Models** (2025, IEEE RA-L) ★★★☆☆
  `wiki/papers/co-navgpt-multi-robot-cooperative-visual.md`
- [ ] **LLM-A*: Large Language Model Enhanced Incremental Heuristic Search on Path Planning** (2024, ACL Findings) ★★★☆☆
  `wiki/papers/llm-large-language-model-enhanced-incremental.md`
- [ ] **VoroNav: Voronoi-based Zero-shot Object Navigation with Large Language Model** (2024, ICML) ★★★☆☆
  `wiki/papers/voronav-voronoi-based-zero-shot-object.md`
- [ ] **LLM-Planner: Few-Shot Grounded Planning for Embodied Agents with Large Language Models** (2023, ICCV) ★★★☆☆
  `wiki/papers/llm-planner-few-shot-grounded-planning.md`
- [ ] **CogNav: Cognitive Process Modeling for Object Goal Navigation with LLMs** (2025, CVPR) ★★★☆☆
  `wiki/papers/cognav-cognitive-process-modeling-object-goal.md`
- [ ] **NavGPT-2: Unleashing Navigational Reasoning Capability for Large Vision-Language Models** (2024, ECCV) ★★★☆☆ · 97 citations
  `wiki/papers/navgpt-unleashing-navigational-reasoning-capability-large.md`
- [ ] **Navigation with Large Language Models: Semantic Guesswork as a Heuristic for Planning** (2023, CoRL) ★★★☆☆
  `wiki/papers/navigation-large-language-models-semantic-guesswork.md`
- [ ] **MapGPT: Map-Guided Prompting with Adaptive Path Planning for Vision-and-Language Navigation** (2024, ACL) ★★★☆☆
  `wiki/papers/chen-et-al-2024-mapgpt.md`
- [ ] **MC-GPT: Empowering Vision-and-Language Navigation with Memory Map and Reasoning Chains** (2024, IEEE T-ITS) ★★★☆☆
  `wiki/papers/mc-gpt-empowering-vision-language-navigation.md`

### Zero-Shot & Open-Vocabulary (5 papers, ~1h00m)
*Navigation without task-specific training, using CLIP/VLM/LLM capabilities*

- [ ] **CLIP-Nav: Using CLIP for Zero-Shot Vision-and-Language Navigation** (2022, CoRL Workshop) ★★★☆☆
  `wiki/papers/clip-nav-using-clip-zero-shot.md`
- [ ] **VLN-Game: Vision-Language Equilibrium Search for Zero-Shot Semantic Navigation** (2024, IEEE RA-L) ★★★☆☆
  `wiki/papers/vln-game-vision-language-equilibrium-search.md`
- [ ] **Open-World Object Manipulation using Pre-Trained Vision-Language Models** (2023, CoRL) ★★★☆☆
  `wiki/papers/open-world-object-manipulation-using-pre.md`
- [ ] **GC-VLN: Instruction as Graph Constraints for Training-free Vision-and-Language Navigation** (2025, arXiv) ★★★☆☆
  `wiki/papers/gc-vln-instruction-graph-constraints-training.md`
- [ ] **ESC: Exploration with Soft Commonsense Constraints for Zero-shot Object Navigation** (2023, ICML) ★★★☆☆
  `wiki/papers/esc-exploration-soft-commonsense-constraints-zero.md`

### Attention & History-Based VLN (9 papers, ~1h48m)
*Transformer-based VLN agents with attention over observation history*

- [ ] **Vision-Language Navigation: A Survey and Taxonomy** (2022, IEEE TNNLS) ★★★☆☆
  `wiki/papers/vision-language-navigation-survey-taxonomy.md`
- [ ] **Dual-Anchoring: State Drift in VLN** (2026, arXiv) ★★★☆☆
  `wiki/papers/dual-anchoring-state-drift-vln.md`
- [ ] **OmniNav: A Unified Framework for Prospective Exploration and Visual-Language Navigation** (2026, arXiv) ★★★☆☆
  `wiki/papers/omninav-unified-framework-prospective-exploration-visual.md`
- [ ] **Multimodal Transformer with Variable-length Memory for Vision-and-Language Navigation** (2022, ECCV) ★★★☆☆
  `wiki/papers/multimodal-transformer-variable-length-memory-vision.md`
- [ ] **PONI: Potential Functions for ObjectGoal Navigation with Interaction-free Learning** (2022, CVPR) ★★★☆☆
  `wiki/papers/poni-potential-functions-objectgoal-navigation-interaction.md`
- [ ] **Memory Over Maps: 3D Object Localization Without Reconstruction** (2026, ICRA) ★★★☆☆
  `wiki/papers/memory-over-maps-3d-object-localization.md`
- [ ] **Towards Learning a Generalist Model for Embodied Navigation** (2024, CVPR) ★★★☆☆
  `wiki/papers/towards-learning-generalist-model-embodied-navigation.md`
- [ ] **Lookahead Exploration with Neural Radiance Representation for Continuous Vision-Language Navigation** (2024, CVPR) ★★★☆☆
  `wiki/papers/lookahead-exploration-neural-radiance-representation-continuous.md`
- [ ] **NaviTrace: Evaluating Embodied Navigation of Vision-Language Models** (2025, ICRA) ★★★☆☆
  `wiki/papers/navitrace-evaluating-embodied-navigation.md`

### Topological & Map-Based Navigation (1 papers, ~0h12m)
*Graph-based spatial maps for routing and path planning*

- [ ] **MemoNav: Working Memory Model for Visual Navigation** (2024, CVPR) ★★★☆☆
  `wiki/papers/memonav-working-memory-model-visual-navigation.md`

### Aerial & Autonomous Driving (3 papers, ~0h36m)
*Navigation in aerial vehicles and road vehicles*

- [ ] **Diffusion-Based Planning for Autonomous Driving with Flexible Guidance** (2025, ICLR) ★★★☆☆
  `wiki/papers/diffusion-based-planning-autonomous-driving-flexible.md`
- [ ] **DVGT-2: Vision-Geometry-Action Model for Autonomous Driving at Scale** (2026, ECCV) ★★★☆☆
  `wiki/papers/zuo-et-al-2026-dvgt.md`
- [ ] **SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving** (2025, CVPR) ★★★☆☆
  `wiki/papers/li-et-al-2025-spacedrive.md`

---

## Phase 3 — Background Reading (34 papers, ~2h 50m)

Skim only: abstract + figures + conclusion. Skip unless directly relevant to your work.

### Foundation Models & VLA
- [ ] WorldMAP: Bootstrapping with World Models (2026, ) ★☆☆☆☆
  `wiki/papers/worldmap-bootstrapping-world-models.md`
- [ ] Language-Conditioned World Modeling (2026, arXiv) ★☆☆☆☆
  `wiki/papers/language-conditioned-world-modeling.md`

### Scene Graphs & Spatial Memory
- [ ] MSGNav: 3D Scene Graphs (2026, arXiv) ★☆☆☆☆
  `wiki/papers/msgnav-3d-scene-graphs.md`

### LLM Planning & Reasoning
- [ ] FiLM-Nav: Efficient VLM Adaptation (2025, arXiv.org) ★☆☆☆☆
  `wiki/papers/film-nav-efficient-vlm-adaptation.md`
- [ ] LLM-Grounder (2023, IEEE International Conference on Robotics and Automation) ★☆☆☆☆
  `wiki/papers/llm-grounder.md`

### Attention & History-Based VLN
- [ ] FSUNav: Fast Safe Universal Navigation (2026, arXiv) ★☆☆☆☆
  `wiki/papers/fsunav-fast-safe-universal-navigation.md`
- [ ] World2Minecraft: Occupancy-Driven Scene Construction (2026, arXiv) ★☆☆☆☆
  `wiki/papers/world2minecraft-occupancy-driven-scene-construction.md`
- [ ] OpenMap: Visual-Language Mapping (2026, arXiv) ★☆☆☆☆
  `wiki/papers/openmap-visual-language-mapping.md`
- [ ] One Map to Find Them All (2026, arXiv) ★☆☆☆☆
  `wiki/papers/one-map-find-them-all.md`
- [ ] Towards Long-Horizon VLN (2024, Computer Vision and Pattern Recognition) ★☆☆☆☆
  `wiki/papers/towards-long-horizon-vln.md`
- [ ] PokeGym: Long-Horizon Benchmark (2026, ) ★☆☆☆☆
  `wiki/papers/pokegym-long-horizon-benchmark.md`
- [ ] UrbanNav (2026, arXiv) ★☆☆☆☆
  `wiki/papers/urbannav.md`
- [ ] SceneTeract: Agentic Affordances (2026, arXiv) ★☆☆☆☆
  `wiki/papers/sceneteract-agentic-affordances.md`
- [ ] AsyncShield: Edge Adapter for VLA (2026, ) ★☆☆☆☆
  `wiki/papers/asyncshield-edge-adapter-vla.md`
- [ ] DIV-Nav: Spatial Relationships (2026, arXiv) ★☆☆☆☆
  `wiki/papers/div-nav-spatial-relationships.md`
- [ ] A Deployable Embodied VLN System (2026, arXiv) ★☆☆☆☆
  `wiki/papers/deployable-embodied-vln-system.md`
- [ ] Instruction-as-State: Semantic Understanding (2026, arXiv) ★☆☆☆☆
  `wiki/papers/instruction-state-semantic-understanding.md`
- [ ] DRIVE-Nav: Directional Reasoning (2026, arXiv) ★☆☆☆☆
  `wiki/papers/drive-nav-directional-reasoning.md`
- [ ] FreqCache: Accelerating Embodied VLN (2026, arXiv) ★☆☆☆☆
  `wiki/papers/freqcache-accelerating-embodied-vln.md`
- [ ] SpaAct: Spatially-Activated Transition Learning (2026, ) ★☆☆☆☆
  `wiki/papers/spaact-spatially-activated-transition-learning.md`
- [ ] ReasonNavi: Global Map Reasoning (2026, arXiv) ★☆☆☆☆
  `wiki/papers/reasonnavi-global-map-reasoning.md`
- [ ] SimWorld-Robotics (2026, arXiv) ★☆☆☆☆
  `wiki/papers/simworld-robotics.md`
- [ ] AsgardBench: Interactive Planning (2026, arXiv) ★☆☆☆☆
  `wiki/papers/asgardbench-interactive-planning.md`
- [ ] Walk With Me: Long-Horizon Social Navigation (2026, arXiv) ★☆☆☆☆
  `wiki/papers/walk-me-long-horizon-social-navigation.md`
- [ ] OmniVLN: Omnidirectional 3D Perception (2026, arXiv) ★☆☆☆☆
  `wiki/papers/omnivln-omnidirectional-3d-perception.md`
- [ ] SysNav: Multi-Level Cooperation (2026, arXiv) ★☆☆☆☆
  `wiki/papers/sysnav-multi-level-cooperation.md`
- [ ] AgentVLN: Agentic VLN (2026, arXiv) ★☆☆☆☆
  `wiki/papers/agentvln-agentic-vln.md`
- [ ] LiveVLN: Breaking Stop-and-Go Loop (2026, ) ★☆☆☆☆
  `wiki/papers/livevln-breaking-stop-go-loop.md`
- [ ] Three-Step Nav: Hierarchical Global-Local Planner (2026, ) ★☆☆☆☆
  `wiki/papers/three-step-nav-hierarchical-global-local.md`

### Topological & Map-Based Navigation
- [ ] RoboHop: Topological Navigation (2026, arXiv) ★☆☆☆☆
  `wiki/papers/robohop-topological-navigation.md`

### Robustness & Failure Recovery
- [ ] Where Did It Go Wrong: Failure Attribution (2026, arXiv) ★☆☆☆☆
  `wiki/papers/where-did-go-wrong-failure-attribution.md`

### Aerial & Autonomous Driving
- [ ] SINGER: Onboard VLN for Drones (2026, arXiv) ★☆☆☆☆
  `wiki/papers/singer-onboard-vln-drones.md`
- [ ] MotionScape: Dynamic UAV Dataset (2026, arXiv) ★☆☆☆☆
  `wiki/papers/motionscape-dynamic-uav-dataset.md`
- [ ] Vision-Language Navigation for UAVs (2026, arXiv) ★☆☆☆☆
  `wiki/papers/vision-language-navigation-uavs.md`

---

## Reading Notes Template

For each ★★★★ paper, record:
```
### [Paper title]
**1-sentence summary**:
**Key contribution**:
**Limitation relevant to my work**:
**Connection to closed-loop FM↔SG**:
```
