---
title: "Describe Anything, Anywhere, at Any Moment (DAAAM)"
slug: describe-anything-anywhere-any-moment
arxiv: "2512.00565"
venue: CVPR
year: 2025
tags: [scene-graph, spatio-temporal, 4D-understanding, VLM, memory, open-vocabulary, embodied-ai, CV]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "3f1b0487cf5b94fcb3000b95335fe6b058fb4538"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 5
keywords: [DAAAM, 4D scene graph, spatio-temporal memory, hierarchical SG, localized captioning, tool-calling agent, SQA, NaVQA]
domain: CV
code_url: ""
cited_by: []
---

## Problem

Rich open-vocabulary 3D scene understanding requires spatially grounded semantic descriptions, but existing methods face a trade-off: generating detailed descriptions is slow (can't run in real-time), or spatial grounding is imprecise. A framework that provides real-time, spatially and temporally consistent semantic understanding for large-scale 4D environments is needed.

## Key idea

DAAAM: a spatio-temporal memory framework that uses localized captioning models to generate rich semantic descriptions grounded in 3D geometry. An optimization-based frontend with batch processing accelerates inference by 10x. Descriptions are stored in a **hierarchical 4D scene graph** (4D SG) — a globally consistent spatiotemporal memory. The 4D SG interfaces with a tool-calling agent for reasoning and inference.

## Method

1. **Localized Captioning**: Use Describe Anything Model (DAM) to generate spatially grounded, detailed descriptions of scene elements.
2. **Optimization Frontend**: Batch-process captioning inference for real-time performance (10x speedup).
3. **Hierarchical 4D Scene Graph**: Build spatiotemporally consistent graph with detailed, geometrically grounded descriptions at each node.
4. **Tool-Calling Agent Interface**: 4D SG serves as a memory that an LLM agent can query via tool calls for spatial-temporal QA and task grounding.

## Results

- +53.6% OC-NaVQA question accuracy vs. best baseline
- -21.9% position error, -21.6% temporal error on NaVQA
- +27.8% SG3D task grounding accuracy
- State-of-the-art on spatio-temporal QA benchmarks

## Limitations

- Requires high-quality localized captioning (DAM); performance depends on caption quality
- 4D SG construction requires complete RGB-D video stream
- Tool-calling agent interface adds latency for interactive queries

## Open questions

- Can 4D SG be built incrementally online during robot operation?
- How does it handle highly dynamic scenes with rapidly changing objects?

## My take

Strong contribution to the scene graph + rich semantics space. The 4D (3D + time) extension is important for temporal reasoning in navigation and QA. The 10x inference speedup from batch processing is practically significant. The tool-calling agent interface is a forward-looking design for LLM-agent integration.

## Related

- [[scene-graph]] — 4D scene graph is the core representation
- [[scene-graph-memory]] — primary research area
- [[open-vocabulary-perception]] — uses open-vocabulary captioning models
