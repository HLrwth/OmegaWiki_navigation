---
title: "Vision-and-Language Navigation Today and Tomorrow: A Survey in the Era of Foundation Models"
slug: vision-language-navigation-today-tomorrow-survey
arxiv: ""
venue: "TMLR"
year: 2024
tags: [VLN, vision-language-navigation, survey, foundation-models, LLM, VLM, embodied-ai]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "03c0a606b8f9bdbc4832cb061ad524fb5d16287b"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 81
keywords: [VLN survey, foundation models, embodied planning, reasoning, zero-shot navigation, VLM, LLM navigation]
domain: CV
code_url: ""
cited_by: []
---

## Problem

The VLN field has been rapidly transformed by foundation models (LLMs, VLMs). A principled survey organizing current methods and identifying opportunities for foundation model integration in VLN is needed to guide the research community.

## Key idea

A top-down review of VLN research organized around a **principled framework for embodied planning and reasoning**. Emphasizes current methods and future opportunities for leveraging foundation models (LLMs, VLMs) to address VLN challenges including perception, instruction grounding, planning, and generalization.

## Method

Survey covers: (1) classical VLN architectures (recurrent, transformer, graph-based); (2) foundation model integration (LLM-augmented planning, VLM zero-shot navigation); (3) emerging paradigms (world models, chain-of-thought reasoning, embodied agents); (4) open challenges and future directions.

## Results

- Comprehensive taxonomy of VLN challenges and approaches in the foundation model era
- Identifies key gaps: long-horizon planning, error recovery, sim-to-real transfer, instruction generalization
- Documents state-of-the-art methods on R2R, REVERIE, SOON benchmarks

## Limitations

- Survey nature; no new technical contributions
- Rapidly evolving field may outpace survey coverage

## Open questions

- How to benchmark VLN in open-world settings beyond fixed simulation environments?
- What is the right interface between foundation models and robot action primitives?

## My take

A useful contemporary survey for VLN in the LLM/VLM era, complementing the earlier Wu et al. 2022 survey. The emphasis on foundation model integration is timely. Good companion reading to the primary papers in this wiki.

## Related

- [[vision-language-navigation]] — primary topic surveyed
- [[vision-language-navigation-survey-taxonomy]] — earlier VLN survey for comparison
