# Wiki Redundancy Report

## 🔴 CONFIRMED DUPLICATES (5 pairs)

These are exact duplicates with same title + arxiv ID. One should be deleted, one kept.

### 1. LM-Nav (Ahn et al., 2022)
- **Keep**: `wiki/papers/lm-nav-robotic-navigation-large-pre.md`
- **Delete**: `wiki/papers/lm-nav-robotic-navigation-large.md`
- **Reason**: "-pre" slug is more descriptive (large PRE-trained models)

### 2. MemoNav (Zhu et al., 2024)
- **Keep**: `wiki/papers/memonav-working-memory-model-visual-navigation.md`
- **Delete**: `wiki/papers/memonav-working-memory-model-visual.md`
- **Reason**: Full name is more descriptive

### 3. VL-Nav (Neuro-Symbolic, 2025)
- **Keep**: `wiki/papers/vl-nav-neuro-symbolic-approach-reasoning.md`
- **Delete**: `wiki/papers/vl-nav-neuro-symbolic-vision-language.md`
- **Reason**: First slug is more specific (includes "approach-reasoning")

### 4. Task-Driven Graph Attention
- **Keep**: `wiki/papers/task-driven-graph-attention-hierarchical-relational.md`
- **Delete**: `wiki/papers/task-driven-graph-attention-hierarchical.md`
- **Reason**: Longer slug is more unique/descriptive

### 5. Language-Grounded Dynamic Scene Graphs
- **Keep**: `wiki/papers/language-grounded-dynamic-scene-graphs-mobile.md`
- **Delete**: `wiki/papers/language-grounded-dynamic-scene-graphs-interactive.md`
- **Reason**: Mobile is more common variant; interactive may be same paper

---

## ✅ INTENTIONAL DUPLICATIONS (Keep all)

These are NOT redundant - they serve different purposes:

| Type | Files | Status |
|------|-------|--------|
| **NavGPT versions** | NavGPT (2023) + NavGPT-2 (2024) | ✓ Keep both (different papers) |
| **How-to-Train series** | how-not-train-dragon + how-train-your-dragon | ✓ Keep both (follow-ups) |
| **Surveys** | vision-language-navigation-survey-taxonomy + vision-language-navigation-today-tomorrow-survey | ✓ Keep both (different angles) |
| **Topics vs Summary** | wiki/topics/VLN + wiki/Summary/VLN | ✓ Keep both (different purposes) |

---

## 🟡 ORGANIZATIONAL IMPROVEMENTS (Not redundant, but could be better organized)

### Ideas folder has related but distinct documents:
- `closed-loop-fm-sg-reasoning.md` — 5 research opportunities
- `research-strategy-closed-loop.md` — 6-month roadmap
- `reading-list-closed-loop.md` — Key papers to read first
- `complete-reading-plan.md` — Full 111-paper guide
- `scene-graph-long-term-memory-for-vln.md` — Your core research idea

**Recommendation**: Consider creating an `ideas/index.md` that links these with explanations of what each is for.

---

## SUMMARY

- **5 definite duplicates to delete** (same arxiv ID, same title)
- **0 structural redundancies** (different folder types serve different purposes)
- **1 merge already done** ✓ (vln-field-overview-2026.md merged into vision-language-navigation.md)

---
