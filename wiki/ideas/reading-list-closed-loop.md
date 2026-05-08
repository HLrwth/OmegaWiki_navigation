---
title: "Essential Reading: Foundation Models, Scene Graphs, and Reasoning"
type: research-reading-list
date_created: 2026-05-02
research_area: Closed-Loop FM ↔ SG Reasoning
tags: []
priority: 3
---

# Essential Reading for Your Research

Before you start implementing, read these papers from your corpus in this order. **Estimated time: 8-12 hours total.**

---

## Tier 1: Core Components (Read First — 3-4 hours)

### 1. ConceptGraphs: Open-Vocabulary 3D Scene Graphs for Perception and Planning
**File**: `wiki/papers/conceptgraphs-open-vocabulary-3d-scene-graphs.md`

**Why**: This is the most-connected paper in your entire corpus (9 edges). It defines the SG representation you'll use.

**What to learn**:
- What does a scene graph look like? (objects + spatial relations + visual embeddings)
- How are open-vocabulary features attached? (CLIP embeddings)
- What queries can you ask of a scene graph?
- Where are the efficiency bottlenecks?

**Key insights for your research**:
- Graphs are queryable: "where is the mug?" → returns 3D location
- Open-vocabulary: any object, not fixed ontology
- Can augment with visual features: each node has CLIP embedding
- → Your closed-loop reasoning can query this structure

**Critical question to answer**: "What information does ConceptGraphs provide that could help disambiguate FM predictions?"

---

### 2. GNM: A General Navigation Model to Drive Any Robot
**File**: `wiki/papers/gnm-general-navigation-model-drive-any.md`

**Why**: This is the foundation model you'll likely use as your "FM" component. Understanding its outputs is crucial.

**What to learn**:
- What is GNM's input? (current image, goal image)
- What is its output? (waypoint or action)
- How does it generalize across robots?
- What are its failure modes?

**Key insights for your research**:
- Outputs waypoints in egocentric coordinates (relative to robot)
- Works zero-shot on unseen embodiments
- → Your closed-loop reasoning needs to convert waypoint to absolute coords (SG space), validate, and potentially re-rank

**Critical question**: "When GNM outputs top-5 waypoint candidates, which are most consistent with the current SG state?"

---

### 3. Hierarchical Open-Vocabulary 3D Scene Graphs for Language-Grounded Robot Navigation
**File**: `wiki/papers/hierarchical-open-vocabulary-3d-scene-graphs.md`

**Why**: This shows how to add hierarchy to scene graphs (floor → room → object), which is essential for your reasoning.

**What to learn**:
- How to organize SG hierarchically?
- What's the Voronoi graph for multi-floor navigation?
- How does hierarchy help queries?

**Key insights for your research**:
- Hierarchy reduces SG size by 75% (computational benefit for your reasoning)
- Multi-level queries: "couch in living room on floor 2"
- → Your closed-loop reasoning benefits from this structure for validation and recovery

**Critical question**: "Can I use the SG hierarchy to validate whether FM's target is reachable (same floor, accessible via stairs)?"

---

## Tier 2: Failure & Reasoning (Read Second — 2-3 hours)

### 4. Where Did It Go Wrong: Failure Attribution for Embodied Navigation
**File**: `wiki/papers/where-did-go-wrong-failure-attribution.md`

**Why**: This paper is the only one in your corpus that systematically studies VLN failures. Directly relevant to Opportunity 3 (failure attribution).

**What to learn**:
- What are the major VLN failure modes?
- How to classify failures? (perception, planning, execution)
- Can failures be detected or predicted?

**Key insights for your research**:
- Failures are classified into types (not binary: success/failure)
- Different failure types have different signals (FM output uncertainty, SG mismatch, etc.)
- → You can extend this classification with SG information

**Critical question**: "Can I detect failures earlier by comparing FM predictions to SG state before the robot collides?"

---

### 5. NavGPT: Explicit Reasoning for Vision-Language Navigation
**File**: `wiki/papers/navgpt-explicit-reasoning-vision-language-navigation.md`

**Why**: Shows how to use LLMs (like GPT-4) for navigation reasoning. Relevant for implementing your reasoning loop.

**What to learn**:
- How to prompt an LLM for navigation reasoning?
- What does "chain-of-thought" for navigation look like?
- When and how to use LLMs vs. learned models?

**Key insights for your research**:
- LLMs can provide interpretable reasoning over SG
- Can use LLM to: rank actions, detect errors, suggest recovery
- → Your closed-loop reasoning can use LLM as the "reasoning engine"

**Critical question**: "Can I use GPT-4 to reason: 'Given SG state S and FM action A, is A valid? Why or why not?'"

---

## Tier 3: Optional Depth (Read if Interested — 2-3 hours)

### 6. MC-GPT: Empowering Vision-Language Navigation with Map-Guided Prompting
**File**: `wiki/papers/mc-gpt-empowering-vision-language-navigation.md`

**Why**: Combines topological maps + LLM reasoning for VLN. Closest to your closed-loop approach.

**What to learn**:
- How to guide LLM reasoning with map structure?
- What's "neural chain-of-thought" (NCoT)?
- How does map structure improve reasoning?

**Key insights for your research**:
- Your SG is similar to their topological map (but richer: spatial relations + object attributes)
- LLM reasoning over maps works
- → Your approach is a natural extension: LLM reasoning over SGs

---

### 7. Dynamic Open-Vocabulary 3D Scene Graphs for Long-Term Language-Guided Mobile Manipulation
**File**: `wiki/papers/dynamic-open-vocabulary-3d-scene-graphs.md`

**Why**: Shows how SGs can be updated dynamically (not static). Relevant for Opportunity 4 (active refinement).

**What to learn**:
- How to update SGs as the environment changes?
- What's the cost of dynamic updates?
- How to handle moving objects?

**Key insights for your research**:
- SG updates can be incremental (not full rebuild)
- Uncertainty tracking: which parts of SG are fresh vs. stale?
- → You can use this for active refinement (which parts need updating?)

---

## Reading Strategy

### First Pass (Skim): 30 min per paper
- Read title, abstract, problem statement, key idea
- Skim figures and tables
- Read conclusion

### Second Pass (Deep): 30-60 min per paper
- Read method section
- Understand the technical contribution
- Note: what problem do they solve? What problems do they NOT solve?

### Synthesis: 1-2 hours
- Create a 2-page summary connecting all papers:
  - ConceptGraphs (SG structure) + GNM (FM outputs) → Where can FM + SG conflict?
  - NavGPT (reasoning) → How to resolve conflicts?
  - "Where Did It Go Wrong" (failures) → What failures can SG detect?
  - HOV-SG (hierarchy) → What hierarchy helps reasoning?

---

## Key Takeaways Per Paper

### ConceptGraphs
- ✓ Scene graphs are queryable, language-aligned, scale to large environments
- ✗ Construction is offline, slow
- → **Your use**: query SGs to validate FM actions

### GNM
- ✓ Works zero-shot across embodiments
- ✗ Can fail on visual ambiguity, hallucinate obstacles
- → **Your use**: when GNM is uncertain, consult SG

### HOV-SG
- ✓ Hierarchical structure reduces size, supports multi-level queries
- ✗ Requires full environment scan first
- → **Your use**: validate whether target is reachable (same floor, has path)

### Where Did It Go Wrong
- ✓ Failures are classifiable, not random
- ✗ Doesn't propose recovery strategies
- → **Your use**: classify failures as FM-error or SG-error, enable recovery

### NavGPT
- ✓ LLMs can reason over navigation structure
- ✗ Doesn't integrate with scene graphs
- → **Your use**: use LLM to reason over SG to validate/re-rank FM actions

### MC-GPT
- ✓ Topological maps + LLM reasoning works
- ✗ Map is simpler than SG (no object attributes, relations)
- → **Your use**: SG-based reasoning is richer version of map-based reasoning

### Dynamic SGs
- ✓ SGs can be incrementally updated
- ✗ Update cost is non-trivial
- → **Your use**: guide updates to high-uncertainty regions (Opportunity 4)

---

## Questions to Answer During Reading

For each paper, answer:

1. **What problem does it solve?** (in 1 sentence)
2. **What's the key technical idea?** (in 1 sentence)
3. **How does it connect to closed-loop FM-SG reasoning?** (in 2 sentences)
4. **What's left unsolved that's relevant to your work?** (1-2 limitations)

---

## After Reading: Test Your Understanding

Create a simple diagram showing:

```
Input: FM outputs (top-5 waypoints + confidence scores)
       Current observation (image)
       SG state (objects, rooms, spatial relations)

Your reasoning process:
  1. Validate each waypoint against SG (is it in navigable space?)
  2. Rank by consistency with instruction + SG
  3. Check FM confidence
  4. If confidence low, use SG topological backup

Output: Selected waypoint (validated and ranked)
```

If you can explain this in your own words after reading, you're ready to start implementing.

---

## Additional Papers (Optional Deep Dives)

If you have extra time and want deeper understanding:

- **ViNT** (vision-language-action foundation model, predecessor to GNM)
- **OmniVLA** (recent VLA combining vision + language + action)
- **ConceptGraphs follow-ups** (how others use ConceptGraphs)
- **Failure analysis papers** (beyond "Where Did It Go Wrong")

But these are NOT critical for Phase 1 (Disambiguation). Start with Tier 1 + 2.

---

## Timeline

| Time | Activity |
|------|----------|
| Days 1-2 | Read Tier 1 papers (ConceptGraphs, GNM, HOV-SG) |
| Days 3-4 | Read Tier 2 papers (Failure analysis, NavGPT, MC-GPT) |
| Days 5-6 | Synthesis: create diagram and summary |
| Days 7+ | Ready to start implementing Opportunity 1 (Disambiguation) |

---
