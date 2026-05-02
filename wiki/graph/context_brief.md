# Query Pack (general)

_Auto-generated compressed context. Do not edit._

## Claims (35 total)
- [weakly_supported] 3D positional encodings improve VLM trajectory planning accuracy over textual digit tokens (conf: 0.68)
- [weakly_supported] Asynchronous hierarchical VLA control achieves robust real-time navigation despite high-latency remote inference (conf: 0.7)
- [supported] LLM-driven cognitive state machines improve object goal navigation success rate over heuristic and implicit-learning baselines (conf: 0.8)
- [supported] Constraint-driven instruction decomposition outperforms direct LLM reasoning for zero-shot VLN (conf: 0.76)
- [supported] cross-embodiment-navigation-foundation-model-feasible (conf: 0.8)
- [supported] Dual-scale graph encoding combining coarse global maps and fine local observations outperforms single-scale VLN agents (conf: 0.85)
- [supported] Explicit LLM chain-of-thought reasoning enables interpretable VLN with high-level planning capabilities (conf: 0.85)
- [supported] Game-theoretic vision-language equilibrium search enables SOTA zero-shot object and language-description navigation (conf: 0.78)
- [supported] General instruction and object understanding is the primary bottleneck for unified embodied navigation, not policy learning (conf: 0.78)
- [weakly_supported] Providing GPT-4 with a structured online map significantly improves zero-shot VLN performance (conf: 0.72)
- [supported] GNN policies on 3D scene graphs outperform visuomotor baselines for object search navigation (conf: 0.75)
- [supported] Hierarchical ViT encoding of full navigation history improves VLN performance across instruction types and trajectory lengths (conf: 0.9)
- [supported] Hierarchical multi-modal scene graphs enable fast-slow VLN reasoning with 82% latency reduction (conf: 0.8)
- [supported] interaction-free-learning-achieves-sota-objectnav-efficiency (conf: 0.82)
- [weakly_supported] Joint geometry and action prediction in a unified model improves autonomous driving (conf: 0.62)
- [supported] Grounding LLM plans with skill affordance functions enables s
## Open Gaps
_Auto-generated open questions. Do not edit._
- [paper/causalnav-long-term-embodied-navigation-system] How does Embodied Graph scale to city-wide navigation?
- [paper/causalnav-long-term-embodied-navigation-system] Can it be integrated with GNSS and HD maps for autonomous driving applications?
- [paper/clip-nav-using-clip-zero-shot] Can CLIP-Nav be improved with memory over the visited trajectory?
- [paper/clip-nav-using-clip-zero-shot] How does it compare with more recent VLM-based navigation agents?
- [paper/co-navgpt-multi-robot-cooperative-visual] How does Co-NavGPT scale to larger robot teams (>4 robots)?
- [paper/co-navgpt-multi-robot-cooperative-visual] Can the global map be replaced by a scene graph for richer semantic frontier scoring?
- [paper/cognav-cognitive-process-modeling-object-goal] Can CogNav generalize to real-robot ObjectNav with noisy sensing?
- [paper/cognav-cognitive-process-modeling-object-goal] How does the FSM design scale to more complex multi-object tasks?
- [paper/conceptgraphs-open-vocabulary-3d-scene-graphs] Can ConceptGraphs support real-time incremental construction at robot navigation speed?
- [paper/conceptgraphs-open-vocabulary-3d-scene-graphs] How does graph accuracy degrade as environment size grows?
- [paper/conceptgraphs-open-vocabulary-3d-scene-graphs] Can spatial relationships be learned rather than LLM-prompted?
- [paper/cows-pasture-baselines-benchmarks-language-driven] How to better ground spatial language descriptions in navigatio
## Papers (111 total)
- [1] AgentVLN: Agentic VLN
- [1] AsgardBench: Interactive Planning
- [1] AsyncShield: Edge Adapter for VLA
- [3] CausalNav: A Long-term Embodied Navigation System for Autonomous Mobile Robots in Dynamic Outdoor Scenarios (Robotics)
- [3] MapGPT: Map-Guided Prompting with Adaptive Path Planning for Vision-and-Language Navigation (NLP)
- [3] CLIP-Nav: Using CLIP for Zero-Shot Vision-and-Language Navigation (Robotics)
- [3] Co-NavGPT: Multi-Robot Cooperative Visual Semantic Navigation Using Vision Language Models (Robotics)
- [3] CogNav: Cognitive Process Modeling for Object Goal Navigation with LLMs (Robotics)
- [4] ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning (Robotics)
- [4] CoWs on Pasture: Baselines and Benchmarks for Language-Driven Zero-Shot Object Navigation (Robotics)
- [1] A Deployable Embodied VLN System
- [3] Describe Anything, Anywhere, at Any Moment (DAAAM) (CV)
- [1] DIV-Nav: Spatial Relationships
- [1] DRIVE-Nav: Directional Reasoning
- [3] Dual-Anchoring: State Drift in VLN
## Recent Relationships (74 total)
  say-grounding-language-robotic-affordances --inspired_by--> llm-planner-few-shot-grounded-planning
  say-grounding-language-robotic-affordances --inspired_by--> saynav-grounding-large-language-models-dynamic
  say-grounding-language-robotic-affordances --inspired_by--> sayplan-grounding-large-language-models-using
  hirose-et-al-2026-asyncvla --extends--> vint-foundation-model-visual-navigation
  hirose-et-al-2026-asyncvla --inspired_by--> gnm-general-navigation-model-drive-any
  fsr-vln-fast-slow-reasoning-vision --inspired_by--> hierarchical-open-vocabulary-3d-scene-graphs
  task-driven-graph-attention-hierarchical-relational --inspired_by--> conceptgraphs-open-vocabulary-3d-scene-graphs
  lm-nav-robotic-navigation-large-pre --inspired_by--> visual-language-maps-robot-navigation
  memory-over-maps-3d-object-localization --inspired_by--> object-goal-navigation-using-goal-oriented
  drive-nav-directional-reasoning --inspired_by--> think-global-act-local-dual-scale
  llm-large-languag
