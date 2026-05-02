---
title: "Complete Reading Plan: All 111 VLN Papers"
type: reading-guide
date_created: 2026-05-02
total_papers: 111
estimated_hours: 28
---

# Complete Reading Plan: All 111 Papers

**Total papers**: 111  
**Estimated time**: 25-30 hours (skim pace)  
**Realistic pace**: 2-3 papers/day → 1.5-2 months  

---

## Quick Stats

| Category | Count | Avg Importance | Time |
|----------|-------|-----------------|------|
| Importance 5 | 2 | 5.0 | 0.5 hrs |
| Importance 4 | 20 | 4.0 | 5.0 hrs |
| Importance 3 | 54 | 3.0 | 13.5 hrs |
| Importance 1-2 | 35 | 1.5 | 5.8 hrs |

---

## Phase 1: Seminal Works (Foundation) — 1-2 days

**Goal**: Understand the field's anchors and current frontier.  
**Time**: 5.5 hours  
**Papers**: 22 (Importance 4-5)

### Read Carefully (20 mins each):
1. ✓ ViNT: A Foundation Model for Visual Navigation (2023, Imp 5)
2. ✓ Do As I Can, Not As I Say: Grounding Language in Robotic Affordances (2022, Imp 5)

### Read Thoroughly (15 mins each):
3. VLingNav: Embodied Navigation with Adaptive Reasoning and Visual-Assisted Linguistic Memory (2026)
4. Embodied Navigation Foundation Model (NavFoM) (2025)
5. Navigation World Models (2025)
6. ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning (2024)
7. Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation (2024)
8. NavGPT: Explicit Reasoning in Vision-and-Language Navigation with Large Language Models (2024)
9. NavGPT-2: Unleashing Navigational Reasoning Capability for Large Vision-Language Models (2024)
10. SG-Nav: Online 3D Scene Graph Prompting for LLM-based Zero-shot Object Navigation (2024)
11. VLFM: Vision-Language Frontier Maps for Zero-Shot Semantic Navigation (2024)
12. CoWs on Pasture: Baselines and Benchmarks (2023)
13. GNM: A General Navigation Model to Drive Any Robot (2023)
14. Modeling Dynamic Environments with Scene Graph Memory (2023)
15. SayPlan: Grounding Large Language Models using 3D Scene Graphs (2023)
16. Visual Language Maps for Robot Navigation (2023)
17. LM-Nav: Robotic Navigation with Large Pre-Trained Models (2022)
18. Think Global, Act Local: Dual-scale Graph Transformer for VLN (2022)
19. History Aware Multimodal Transformer for VLN (2021)
20. Object Goal Navigation using Goal-Oriented Semantic Exploration (2020)

**Checkpoint**: By end of Phase 1, you should understand:
- What are foundation models for navigation? (ViNT, GNM, NavFoM)
- What are scene graphs and why are they useful? (ConceptGraphs, HOV-SG)
- How do LLMs help navigation? (NavGPT, SayPlan, LM-Nav)
- What's the current SOTA approach?

---

## Phase 2: Core Topics Deep Dives — Days 3-8

**Goal**: Understand each major research direction in depth.  
**Time**: 13.5 hours  
**Papers**: 54 (Importance 3)

### Topic A: Foundation Models & Cross-Embodiment (6 papers)
- Embodied Navigation Foundation Model (NavFoM) ✓ (in Phase 1)
- GNM ✓ (in Phase 1)
- Uni-NaVid: A Video-based Vision-Language-Action Model
- Pushing the Limits of Cross-Embodiment Learning
- OmniVLA: An Omni-Modal Vision-Language-Action Model
- AsyncVLA: An Asynchronous VLA for Fast and Robust Navigation on the Edge

**Your question**: How do these models differ in architecture, training data, adaptation?

### Topic B: Scene Graphs & Memory Structures (8 papers)
- ConceptGraphs ✓ (in Phase 1)
- HOV-SG ✓ (in Phase 1)
- Modeling Dynamic Environments with Scene Graph Memory ✓ (in Phase 1)
- Describe Anything, Anywhere, at Any Moment (DAAAM)
- Dynamic Open-Vocabulary 3D Scene Graphs
- Language-Grounded Dynamic Scene Graphs
- RP-SG: Relation Prediction in 3D Scene Graphs
- MemoNav: Working Memory Model for Visual Navigation

**Your question**: What are the trade-offs between static, dynamic, hierarchical SG representations? How do they compare on real environments?

### Topic C: LLM-Based Reasoning & Planning (9 papers)
- NavGPT ✓ (in Phase 1)
- NavGPT-2 ✓ (in Phase 1)
- SayPlan ✓ (in Phase 1)
- LM-Nav ✓ (in Phase 1)
- MC-GPT: Empowering VLN with Memory Map and Reasoning Chains
- LLM-Planner: Few-Shot Grounded Planning for Embodied Agents
- LLM-A*: Large Language Model Enhanced Path Planning
- Learning to Reason over Scene Graphs
- Navigation with Large Language Models: Semantic Guesswork

**Your question**: How do LLMs contribute to navigation? Reasoning? Planning? Memory?

### Topic D: Zero-Shot Navigation (8 papers)
- CoWs on Pasture ✓ (in Phase 1)
- CLIP-Nav: Using CLIP for Zero-Shot VLN (2022)
- ESC: Exploration with Soft Commonsense Constraints
- How To Not Train Your Dragon (training-free ObjNav)
- GC-VLN: Instruction as Graph Constraints
- UniGoal: Towards Universal Zero-shot Goal-oriented Navigation
- VLN-Game: Vision-Language Equilibrium Search
- VoroNav: Voronoi-based Zero-shot Object Navigation

**Your question**: What makes zero-shot approaches work? How do they differ from foundation models?

### Topic E: Long-Horizon & Multi-Step Navigation (6 papers)
- DyNaVLM: Zero-Shot VLN with Dynamic Viewpoints
- FSR-VLN: Fast and Slow Reasoning with Hierarchical Scene Graphs
- GC-VLN ✓ (above)
- Lookahead Exploration with Neural Radiance Representation
- Towards Learning a Generalist Model for Embodied Navigation
- MapGPT: Map-Guided Prompting with Adaptive Path Planning

**Your question**: How do systems handle long-horizon tasks? What memory/planning mechanisms help?

### Topic F: Multi-Robot & Cooperative Navigation (4 papers)
- Co-NavGPT: Multi-Robot Cooperative Visual Semantic Navigation
- DyNaVLM ✓ (above)
- CogNav: Cognitive Process Modeling for Object Goal Navigation
- OmniNav: A Unified Framework for Prospective Exploration

**Your question**: What new challenges arise with multiple robots? How do they share state?

### Topic G: Robustness, Failure Analysis & Recovery (4 papers)
- Where Did It Go Wrong: Failure Attribution
- CausalNav: A Long-term Embodied Navigation System
- Memory Over Maps: 3D Object Localization Without Reconstruction
- VL-Nav: A Neuro-Symbolic Approach for Reasoning-based VLN

**Your question**: How do systems detect and recover from failures? What's the state of robustness?

### Topic H: Manipulation & Task Planning (7 papers)
- GRID: Scene-Graph-based Instruction-driven Robotic Task Planning
- Language-Grounded Dynamic Scene Graphs (mobile manipulation)
- SayPlan ✓ (above)
- SayNav: Grounding LLMs for Dynamic Planning
- Learning to Reason over Scene Graphs ✓ (above)
- Open-World Object Manipulation using Pre-Trained VLMs
- Task-Driven Graph Attention for Hierarchical Relational Object Navigation

**Your question**: How do navigation and manipulation connect? What role do scene graphs play?

---

## Phase 3: Specialized & Emerging Topics — Days 9-15

**Goal**: Understand specialized domains and future directions.  
**Time**: 5.8 hours  
**Papers**: 35 (Importance 1-2 + remaining Importance 3)

### Topic I: Aerial/Embodiment-Specific Navigation (8 papers)
- SINGER: Onboard VLN for Drones
- Vision-Language Navigation for UAVs
- MotionScape: Dynamic UAV Dataset
- VLM-Loc: Localization in Point Cloud Maps via VLMs
- DVGT-2: Vision-Geometry-Action Model for Autonomous Driving
- SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving
- CausalNav ✓ (above)
- Three-Step Nav: Hierarchical Global-Local Planner

**Your question**: What's unique about drone navigation vs. ground robots? Autonomous driving?

### Topic J: Benchmarks & Evaluation (15 papers)
- R2R-related papers
- PokeGym: Long-Horizon Benchmark
- AsgardBench: Interactive Planning
- SimWorld-Robotics
- UrbanNav
- NaviTrace: Evaluating Embodied Navigation
- Plus various benchmark/dataset papers

**Your question**: How are systems evaluated? What benchmarks matter? What's still missing?

### Topic K: Emerging & Niche Areas (12 papers)
- Walk With Me: Long-Horizon Social Navigation
- FreqCache: Accelerating Embodied VLN
- LiveVLN: Breaking Stop-and-Go Loop
- A Deployable Embodied VLN System
- FSUNav: Fast Safe Universal Navigation
- SceneTeract: Agentic Affordances
- DRIVE-Nav: Directional Reasoning
- Language-Conditioned World Modeling
- AgentVLN: Agentic VLN
- SysNav: Multi-Level Cooperation
- ReasonNavi: Global Map Reasoning
- DIV-Nav: Spatial Relationships

**Your question**: What are emerging sub-areas? Which feel most promising?

---

## How to Track Your Reading

### Create a Reading Log

For each paper, record:

```markdown
## [Date] [Paper Title]

### 1-Sentence Summary
[What's the main idea?]

### Importance: X/5
[Does it deserve this rating?]

### Key Insight for Your Research
[How does it connect to closed-loop FM-SG reasoning?]

### Main Contribution
- [Contribution 1]
- [Contribution 2]

### Related Papers in Corpus
- [[paper-slug-1]]
- [[paper-slug-2]]

### Open Questions from This Paper
- [Question 1]
- [Question 2]

### Your Reaction
[What do you think? Novel? Incremental? Useful?]
```

### Track Progress

Use a simple counter:
- Phase 1: 22/22 ✓
- Phase 2: __/54
- Phase 3: __/35
- **Total: __/111**

### Patterns to Look For

As you read, watch for:

1. **Convergence signals**
   - Which approaches appear in multiple papers?
   - What's the consensus on best practices?
   - What's the frontier vs. well-explored?

2. **Gaps and contradictions**
   - Where do papers disagree?
   - What claims need replication?
   - Where's the uncertainty?

3. **Your research opportunities**
   - Which papers mention "future work" that excites you?
   - What combinations haven't been tried?
   - Where could closed-loop FM-SG reasoning fit?

4. **Technical decisions**
   - What design choices recur?
   - Which ones seem justified? Arbitrary?
   - Where do you see room for improvement?

---

## Speed-Reading Tips

### Skim effectively (Importance 1-2, Benchmarks):
- Read: Title, abstract, introduction, results, conclusion
- Skip: Related work (usually redundant)
- Question: Does this change my understanding? If no, move on.

### Read thoroughly (Importance 3-4):
- Read: Full abstract, introduction, key method section, results
- Skim: Related work, some experimental details
- Read: Conclusion and future work

### Read carefully (Importance 5, your core papers):
- Read: Everything
- Question: Why did they make each choice?
- Take detailed notes

### Use visual scanning:
- Figures first: Often convey 80% of the idea
- Tables: Quantitative comparisons
- Equations: Only if critical to your work

### Time yourself:
- Aim: 15 mins for Importance 3, 20 mins for Importance 4
- If taking longer: Either slow down (okay for important papers) or you're reading too deep (skim more)

---

## Expected Outputs from This Reading

### After Phase 1 (Days 1-2):
- Mental map of the field's structure
- Understanding of 3 pillar methods
- List of top labs/authors

### After Phase 2 (Days 3-8):
- Deep knowledge of each research direction
- Map of which approaches work for which problems
- Sense of what's converging vs. diverging

### After Phase 3 (Days 9-15):
- Understanding of specialized domains
- Knowledge of evaluation benchmarks
- Comprehensive picture of open problems

### Overall (End of reading):
- You can explain the VLN field to someone else
- You can identify where your research fits
- You can spot combinations others haven't tried
- **You're ready to start deep research work**

---

## Contingency: If You Get Overwhelmed

If 111 papers feels like too much:

**Minimum viable reading** (12-15 hours):
- Phase 1 (22 papers) — ALL OF IT
- Phase 2, Topic A, B, C only (23 papers) — Foundation models, SGs, LLM reasoning
- Skip Phase 3 for now

This gives you ~80% of the understanding with ~60% of the time investment.

Then circle back to Phase 2 D-H and Phase 3 after you're familiar with fundamentals.

---

## Next Steps

1. **Print or bookmark** the complete reading guide: `wiki/outputs/complete-reading-guide.txt`
2. **Start with Phase 1**: Set a goal of 2 papers/day
3. **Create a reading log** (wiki page or notebook)
4. **After Phase 1**: Summarize the field in your own words (1-2 pages)
5. **After Phase 2**: Map which approaches solve which problems
6. **After Phase 3**: Identify your research opportunity

---
