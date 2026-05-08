# Query Pack (general)

_Auto-generated compressed context. Do not edit._

## Claims (38 total)
- [weakly_supported] 3D positional encodings improve VLM trajectory planning accuracy over textual digit tokens (conf: 0.68)
- [weakly_supported] Asynchronous hierarchical VLA control achieves robust real-time navigation despite high-latency remote inference (conf: 0.7)
- [supported] LLM-driven cognitive state machines improve object goal navigation success rate over heuristic and implicit-learning baselines (conf: 0.8)
- [supported] Constraint-driven instruction decomposition outperforms direct LLM reasoning for zero-shot VLN (conf: 0.76)
- [supported] Cross-Embodiment Navigation Foundation Models Are Feasible (conf: 0.8)
- [proposed] Cross-layer consistency between topological and semantic scene graph layers detects navigation failures (conf: 0.45)
- [supported] Dual-scale graph encoding combining coarse global maps and fine local observations outperforms single-scale VLN agents (conf: 0.85)
- [supported] Explicit LLM chain-of-thought reasoning enables interpretable VLN with high-level planning capabilities (conf: 0.85)
- [supported] Game-theoretic vision-language equilibrium search enables SOTA zero-shot object and language-description navigation (conf: 0.78)
- [supported] General instruction and object understanding is the primary bottleneck for unified embodied navigation, not policy learning (conf: 0.78)
- [weakly_supported] Providing GPT-4 with a structured online map significantly improves zero-shot VLN performance (conf: 0.72)
- [supported] GNN policies on 3D scene graphs outperform visuomotor baselines for object search navigation (conf: 0.75)
- [supported] Hierarchical ViT encoding of full navigation history improves VLN performance across instruction types and trajectory lengths (conf: 0.9)
- [supported] Hierarchical multi-modal scene graphs enable fast-slow VLN reasoning with 82% latency reduction (conf: 0.8)
- [supported] interaction-free-learning-achieves-sota-objectnav-efficiency (conf: 0.82)
- [weakly_supported] Joint geometry and action prediction
## Open Gaps
_Auto-generated open questions. Do not edit._
- [paper/agentvln-agentic-vln] How portable is the skill library across robots with different sensing, locomotion, and SLAM failure modes?
- [paper/agentvln-agentic-vln] Can the QD-PCoT query mechanism be learned from real robot interventions rather than generated Habitat supervision?
- [paper/agentvln-agentic-vln] Where is the boundary between useful explicit modularity and brittle hand-engineered perception/planning dependencies?
- [paper/asyncshield-edge-adapter-vla] How far does the SE(2) realignment idea extend to aerial robots or legged robots on uneven terrain?
- [paper/asyncshield-edge-adapter-vla] Can a lightweight local multimodal perception model catch semantic mistakes, not only geometric collision risks?
- [paper/asyncshield-edge-adapter-vla] How should AsyncShield coordinate with topological/global planners that issue discrete subgoals rather than local waypoints?
- [paper/causalnav-long-term-embodied-navigation-system] How does Embodied Graph scale to city-wide navigation?
- [paper/causalnav-long-term-embodied-navigation-system] Can it be integrated with GNSS and HD maps for autonomous driving applications?
- [paper/chen-et-al-2024-mapgpt] Can a noisy robot-built topological map preserve the same benefit without simulator-perfect candidate viewpoints?
- [paper/chen-et-al-2024-mapgpt] Can map prompting be combined with learned reachability/distance models from the SPTM/ViNG/GNM lineage?
- [paper/chen-et-al-2024-mapgp
## Papers (115 total)
- [1] AgentVLN: Towards Agentic Vision-and-Language Navigation
- [1] AsgardBench: Interactive Planning
- [1] AsyncShield: A Plug-and-Play Edge Adapter for Asynchronous Cloud-based VLA Navigation
- [3] CausalNav: A Long-term Embodied Navigation System for Autonomous Mobile Robots in Dynamic Outdoor Scenarios (Robotics)
- [3] MapGPT: Map-Guided Prompting with Adaptive Path Planning for Vision-and-Language Navigation (NLP)
- [4] CityWalker: Learning Embodied Urban Navigation from Web-Scale Videos (Robotics)
- [3] CLIP-Nav: Using CLIP for Zero-Shot Vision-and-Language Navigation (Robotics)
- [3] Co-NavGPT: Multi-Robot Cooperative Visual Semantic Navigation Using Vision Language Models (Robotics)
- [3] CogNav: Cognitive Process Modeling for Object Goal Navigation with LLMs (Robotics)
- [4] ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning (Robotics)
- [4] CoWs on Pasture: Baselines and Benchmarks for Language-Driven Zero-Shot Object Navigation (Robotics)
- [1] HiCo-Nav: A Deployable Embodied Vision-Language Navigation System with Hierarchical Cognition and Context-Aware Exploration
- [3] Describe Anything, Anywhere, at Any Moment (DAAAM) (CV)
- [3] Diffusion-Based Planning for Autonomous Driving with Flexible Guidance (Robotics)
- [1] DIV-Nav: Open-Vocabulary Spatial Relationships for Multi-Object Navigation
## Recent Relationships (205 total)
  chen-et-al-2024-mapgpt --addresses_gap--> navgpt-explicit-reasoning-vision-language-navigation
  chen-et-al-2024-mapgpt --supports--> topological-map
  history-aware-multimodal-transformer-vision-language --supports--> hierarchical-history-encoding-improves-vln-long-horizon
  history-aware-multimodal-transformer-vision-language --supports--> variable-length-episode-memory
  multimodal-transformer-variable-length-memory-vision --supports--> variable-length-episode-memory
  multimodal-transformer-variable-length-memory-vision --supports--> variable-length-memory-bank-improves-vln
  dual-anchoring-state-drift-vln --addresses_gap--> multimodal-transformer-variable-length-memory-vision
  hirose-et-al-2025-omnivla --inspired_by--> nomad-goal-masked-diffusion-policies-navigation
  hirose-et-al-2025-omnivla --inspired_by--> learning-drive-anywhere-model-based-reannotation
  hirose-et-al-2025-omnivla --extends--> lelan-learning-language-conditioned-navigation-policy
  nomad-goal-masked-diffus
