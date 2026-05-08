---
title: "SpaceDrive: Infusing Spatial Awareness into VLM-based Autonomous Driving"
slug: "li-et-al-2025-spacedrive"
arxiv: "2512.10719"
venue: "arXiv"
year: 2025
tags: [autonomous-driving, spatial-reasoning, vlm, 3d-positional-encoding, trajectory-planning, end-to-end]
importance: 3
date_added: 2026-04-30
source_type: tex
s2_id: "2d8ad37389dde915df68cf203cf972785446cbcf"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 6
keywords: ["SpaceDrive", "3D positional encoding", "VLM", "autonomous driving", "nuScenes", "Bench2Drive", "trajectory regression"]
key_concepts: [3d-positional-encoding-vlm-planning]
related_papers:
  - zuo-et-al-2026-dvgt
domain: CV
code_url: ""
cited_by: []
---

## Problem

VLM-based driving planners need to reason about metric 3D locations and output continuous waypoints, but language models handle numbers as digit tokens. SpaceDrive identifies two linked problems: current VLMs lack strong 3D pre-training, and digit-wise coordinate generation loses the continuous structure of space.

## Key idea

SpaceDrive keeps the VLM planner but replaces coordinate text with explicit **3D positional encodings**. The same coordinate representation augments visual tokens, replaces coordinates mentioned in text prompts, represents historical ego states, and is decoded by regression rather than digit-by-digit language generation.

## Method

- **Base VLM:** Qwen2.5-VL-7B, fine-tuned with LoRA rank 16. The original vision encoder and vision-language projector are frozen.
- **Depth source:** a frozen Unidepthv2-ViT-L predicts metric depth from surround-view images; depth is projected through camera calibration to 3D coordinates.
- **Visual spatial injection:** each visual patch receives a 3D sine/cosine positional encoding, scaled by a learnable normalization factor, added to the VLM-aligned visual token.
- **Text coordinate replacement:** coordinate substrings in prompts are parsed, converted to the same 3D PE, and inserted behind a PE indicator token instead of being left as digit tokens.
- **Ego-state conditioning:** historical ego waypoints are encoded with the same PE and fed with the ego-state embedding.
- **Output decoding:** when the model emits the PE indicator, the next output state is routed to a PE decoder that regresses metric coordinates with a Huber loss.
- **Tasks:** the same spatial interface supports scene description, counterfactual reasoning over candidate trajectories, and trajectory planning.

## Results

- On nuScenes open-loop planning, **SpaceDrive+** reports average L2 0.32, collision 0.23%, and intersection 1.27%, which the paper marks as SOTA among VLM-based methods under its protocol.
- Without ego status, SpaceDrive still improves over OmniDrive-Q: average L2 1.80 vs 1.98, collision 1.88% vs 3.79%, and intersection 4.21% vs 4.59%.
- On Bench2Drive closed-loop, SpaceDrive+ reports Driving Score 78.02 and Success Rate 55.11%, second among the VLM-based methods in the table behind SimLingo.
- The PE ablation is sharp. For SpaceDrive+, no PE gives Avg L2 0.41, collision 0.60, intersection 4.40; adding visual/text PE gives 0.33/0.23/1.32; adding ego-history PE gives 0.32/0.23/1.27.

## Limitations

- The method depends on metric depth estimation and camera calibration to create useful 3D positional encodings.
- The conclusion notes missing explicit uncertainty handling and no multi-frame temporal memory mechanism.
- Closed-loop performance is strong but not top overall; SimLingo remains ahead among VLM-based planners in the reported Bench2Drive table.
- The work is evaluated on autonomous-driving benchmarks, not indoor navigation or manipulation.

## Open questions

- Can 3D coordinate PE help indoor VLN agents reason about metric constraints without forcing them into full metric-map planning?
- Would uncertainty-aware PE decoding reduce brittle trajectory outputs under bad depth estimates?
- How does this interact with topological-memory approaches that intentionally avoid metric coordinates?

## My take

This is a clean inductive-bias paper: do not ask a language model to spell continuous coordinates. Compared with DVGT-2, SpaceDrive is more VLM-preserving: it keeps the language model and gives it a better spatial interface. For the navigation wiki, the key tension is with topological navigation: when do explicit metric coordinates help, and when are they a liability?

## Related

- [[zuo-et-al-2026-dvgt]]: SpaceDrive injects metric coordinates into a VLM via positional encodings, while DVGT-2 replaces the language bridge with dense geometry reconstruction and action prediction.
- [[3d-positional-encoding-vlm-planning]] (concept)
