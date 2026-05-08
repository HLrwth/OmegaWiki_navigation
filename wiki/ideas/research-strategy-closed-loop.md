---
title: "Your Research Direction: Closed-Loop Reasoning in VLN"
type: research-strategy
date_created: 2026-05-02
tags: []
priority: 3
---

# Your Research Direction: Closed-Loop FM ↔ SG Reasoning

## The Strategic Positioning

You're entering a **high-leverage convergence point** in the VLN field:

```
Field Convergence (2024-2026)
└─→ FM + SG as dominant architecture
    └─→ Gap: How do FM and SG interact?
        └─→ YOUR RESEARCH: Closed-loop reasoning
            ├─ Opportunity 1: Disambiguation (safest start)
            ├─ Opportunity 2: Validation (medium difficulty)
            ├─ Opportunity 3: Failure attribution (highest impact)
            ├─ Opportunity 4: Active refinement (ambitious)
            └─ Opportunity 5: Multi-modal errors (risky, but novel)
```

## Recommended Approach: Start with Opportunity 1 + 3

### Why This Combination

**Opportunity 1 (Disambiguation)** is your **safe foundation**:
- Concrete, measurable problem
- Uses existing FM + SG components
- Low technical barrier to entry
- Clear evaluation metrics
- ~6-8 weeks to first publishable result

**Opportunity 3 (Failure Attribution)** is your **high-impact goal**:
- Directly addresses field's open question: "How to handle failures?"
- Connects to "Where Did It Go Wrong?" (recent paper in your corpus)
- Real-world deployment value
- Enables future work on recovery strategies
- ~12-16 weeks for full treatment

**Combined narrative**: "Disambiguating ambiguous actions AND recovering from failures = robust long-horizon navigation"

---

## Why NOT Start With Opportunity 5

Opportunity 5 (multi-modal errors: both FM and SG wrong) is conceptually interesting but:
- Very hard to evaluate (create test cases where both are wrong?)
- Requires deep understanding of FM failure modes first
- Better to do after you master Opportunities 1-3
- **Defer to Phase 2 of your research** (next project)

---

## Concrete Research Plan (Next 6 Months)

### Month 1-2: Opportunity 1 (Disambiguation)

**Concrete goal**: Show that SG-aware re-ranking improves FM action selection

**Steps**:
1. Pick a foundation model (suggest: **GNM** — simpler than OmniVLA for first prototype)
2. Pick a scene graph system (suggest: **ConceptGraphs** — most mature)
3. Implement a **re-ranker**: given FM top-5 actions + SG state, output ranked actions
   - Simple baseline: LLM prompt "Given SG state X and actions Y, rank by consistency"
   - Learnable version: train a lightweight GNN over SG → outputs action scores
4. Evaluate on **R2R-Val** with focus on ambiguous instructions
5. Write it up as a 4-page workshop paper

**Success metric**: 
- Baseline FM success rate: ~60% on R2R
- Your method: ~65%+ (5% improvement from disambiguation)

**Estimated effort**: 6-8 weeks

---

### Month 2-4: Opportunity 3 (Failure Attribution + Recovery)

**Concrete goal**: Classify failures as FM-error or SG-error, enable recovery

**Steps**:
1. Extend your Phase 1 re-ranker to include **validation layer**
   - Input: FM action, SG state
   - Output: "valid" or "invalid" (with reason)
2. Build **failure classifier**:
   - Collect trajectory data from navigation runs
   - Label failures (FM-error, SG-error, execution-error, or ambiguous)
   - Train a classifier: inputs=(FM outputs, SG state, trajectory trace) → failure type
3. Implement **recovery strategies** per failure type:
   - FM-error: fall back to SG topological path
   - SG-error: trigger local map refinement
   - Ambiguous: request high-confidence action or re-plan
4. Evaluate on **R2R + synthetic failure injection**:
   - Introduce FM hallucinations (false obstacles, non-existent paths)
   - Introduce stale SG (remove recent objects, add ghost objects)
   - Measure: recovery success rate, time-to-recovery
5. Write as full conference paper

**Success metric**:
- Baseline (FM + SG independent): 60% SR, hard fail on error
- Your method: 65% SR, 80% recovery rate on induced errors

**Estimated effort**: 8-10 weeks

---

### Month 4-6: Wrap-up & Publication Strategy

**Opportunity 4 (Active Refinement)** — tackle if time permits:
- Use uncertainty from Phase 1-2 to guide SG updates
- Preliminary results sufficient for workshop

**Writing & submission**:
- Phase 1 + 2 → **main conference paper** (ICLR 2026, CoRL 2026, or ICRA 2027)
- Opportunity 4 → **follow-up workshop or shorter venue**

---

## How Closed-Loop Reasoning Connects to Your Goals

You mentioned: *"use scene graph as a long-term memory"*

Your research makes this practical:

| Aspect | Current State | Your Contribution |
|--------|---------------|-------------------|
| **Memory structure** | SG exists (ConceptGraphs) | ✓ Use as-is |
| **Low-level navigation** | FM works (GNM, OmniVLA) | ✓ Use as-is |
| **Long-term consistency** | ❌ FM doesn't consult SG | → **Closed-loop queries** |
| **Error recovery** | ❌ System fails hard | → **Validation + recovery** |
| **Disambiguation** | ❌ Ambiguous instructions fail | → **SG-based re-ranking** |
| **Active memory management** | ❌ SG is static | → **Uncertainty-guided refinement** |

**Result**: You're not inventing new components—you're making the existing (FM + SG) architecture actually work together.

---

## Key Insights to Keep in Mind

### 1. SG is Infrastructure, Not Magic
- ConceptGraphs, HOV-SG are good enough for your purposes
- Don't try to improve SG construction (everyone wants to; it's hard)
- Focus on: how to *reason* over the SG FM produces

### 2. Failure Recovery is Underexplored
- "Where Did It Go Wrong?" is the only recent VLN paper on failure analysis
- **Your contribution**: connect failure analysis to SG-based recovery
- This is a gap in the field

### 3. Closed-Loop ≠ End-to-End
- You're NOT training a new mega-model (that's hard, requires huge data)
- You're NOT doing complex reinforcement learning
- You ARE: adding a reasoning loop on top of existing components
- → Faster to implement, easier to interpret, smaller data requirements

### 4. Ambiguity is Real & Measurable
- Run GNM on R2R instructions, collect top-k predictions
- Measure: what % have low separation between top-1 and top-2?
- If >30% have ambiguity, your approach is highly relevant
- If <10%, maybe less impactful (but still publishable)

---

## Specific Next Step: Literature Mini-Review

Before you start implementing, read these 5 papers from your corpus:

1. **ConceptGraphs** — understand the SG representation
2. **GNM / OmniVLA** — understand what FM outputs, where it fails
3. **NavGPT** — understand how LLMs can reason about navigation
4. **Where Did It Go Wrong** — understand failure modes
5. **HOV-SG** — understand hierarchical structure (helps with reasoning)

**Time estimate**: 4-6 hours

**Output**: 1-2 page summary of:
- How FMs typically fail (hallucinations, ambiguity, confidence collapse)
- How SGs could help (disambiguation, validation, recovery)
- What reasoning loop would connect them

---

## Open Questions to Answer During Research

These questions should drive your experiments:

1. **Frequency of ambiguity**: What % of navigation steps have ambiguous top-k predictions?
2. **FM-SG alignment**: How often does FM output violate SG constraints?
3. **Recovery value**: When FM fails + you use SG fallback, how often does it succeed?
4. **Computational cost**: Can you do closed-loop reasoning at 10-30 Hz (robot speed)?
5. **Generalization**: Does your method work across different FM (GNM vs. OmniVLA) and SG (ConceptGraphs vs. HOV-SG)?

---

## Risk Mitigation

| Risk | Mitigation |
|------|-----------|
| SG construction is bottleneck (not your focus) | Use pre-built SGs; don't optimize construction |
| FM outputs are perfect (no room for improvement) | Empirically measure failure rates first; pivot if needed |
| Closed-loop reasoning adds latency | Profile latency; show speedup by preventing failures |
| Hard to ground language in SG | Use open-vocabulary embeddings (CLIP); common representation |
| Can't improve much over FM baseline | Focus on failure cases (FM does well on easy cases anyway) |

---

## Why This is Worth Your Time

1. **Positioned at a convergence point**: As the field adopts FM + SG, closed-loop reasoning becomes essential
2. **Addresses real failure modes**: Not a theoretical exercise; real robots fail in these ways
3. **Multi-method relevance**: Your insights apply to any FM + SG combo
4. **Opens a new research thread**: After Opportunities 1-3, 4-5 naturally follow
5. **Deployable**: Unlike some research, this can actually improve deployed navigation systems

---
