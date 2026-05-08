---
slug: llm-grounder
title: "LLM-Grounder: Open-Vocabulary 3D Visual Grounding with Large Language Model as an Agent"
arxiv_id: 2309.12311
s2_id: "9db0247728950788a2b42097d81dc0e24eed6bb2"
citation_checked: 2026-05-08
citation_source: "Semantic Scholar"
citation_count: 167
year: 2023
venue: IEEE International Conference on Robotics and Automation
importance: 1
status: landmark
maturity: 3
tags: [3d-visual-grounding, open-vocabulary, LLM-agent, tool-use, spatial-reasoning]
key_concepts: [open-vocabulary-perception, llm-skill-affordance-grounding, 3d-visual-grounding]
related_papers: [visual-language-maps-robot-navigation, conceptgraphs-open-vocabulary-3d-scene-graphs, lm-nav-robotic-navigation-large-pre]
cited_by: []
---

# LLM-Grounder

## Problem

LLM-Grounder studies open-vocabulary 3D visual grounding: given a natural-language referential expression and a 3D scene, identify the referred object. This is a core primitive for navigation, manipulation, and embodied question answering.

The paper's motivating failure is compositional language. CLIP-based 3D grounding methods such as OpenScene and LERF can match simple noun phrases, but they often behave like bags of words. For a query such as "a chair between dining table and window", they may highlight the chair, table, and window without understanding which object is the target and which objects are landmarks.

## Key idea

LLM-Grounder wraps existing open-vocabulary 3D visual grounders with an LLM agent. The LLM handles language decomposition, tool orchestration, spatial reasoning, and self-critique, while the visual grounder handles simple noun-phrase localization.

The pipeline is zero-shot and open-vocabulary: it uses no labeled 3D-text training data. The LLM parses a complex query into a target object, attributes, landmarks, and spatial relations, calls grounding tools for each piece, receives candidate boxes plus geometric feedback, and reasons over the candidates to choose the final target.

## Method

### Agent loop

LLM-Grounder uses GPT-4 as the central agent. The prompt asks it to:

1. describe the observation and user query,
2. reason about what must be grounded,
3. produce a plan with tool calls,
4. critique the plan,
5. revise or decide when enough evidence is available.

The two main tools are:

- **Target Finder**: grounds target noun phrases such as "wooden chair".
- **Landmark Finder**: grounds landmark objects such as "table" or "window" and reports their relation to the target.

Both tools are backed by CLIP-based 3D visual grounders, either OpenScene or LERF. They return candidate 3D bounding boxes as centroids and sizes. The Target Finder also returns candidate volumes; the Landmark Finder returns distances from target candidates to landmarks. The LLM uses volume, distance, spatial relations, and commonsense to filter and rank candidates.

The key design is decomposition: give the CLIP-based grounder simple noun phrases it can handle, then let the LLM reason about relations after the fact.

## Results

The paper evaluates on the first 14 validation scenes of ScanRefer, containing 998 text-and-3D-object pairs. Accuracy is measured by 3D bounding-box IoU thresholds Acc@0.25 and Acc@0.5.

| Method | Visual grounder | LLM agent | Acc@0.25 up | Acc@0.5 up |
|---|---|---:|---:|---:|
| LERF | LERF | no | 4.4 | 0.3 |
| LLM-Grounder | LERF | GPT-4 | 6.9 | 1.6 |
| OpenScene | OpenScene | no | 13.0 | 5.1 |
| LLM-Grounder | OpenScene | GPT-3.5 | 14.3 | 4.7 |
| LLM-Grounder | OpenScene | GPT-4 | **17.1** | **5.3** |

The trained closed-vocabulary ScanRefer and 3DVG-Transformer baselines are much higher, 34.4/20.1 and 41.5/28.2 respectively, but they use 36K labeled 3D-text training examples and are not directly comparable to the zero-shot open-vocabulary setting.

Ablations show where the LLM helps:

- For low visual difficulty queries, LLM-Grounder improves LERF Acc@0.25 from 10.8 to 15.1 and OpenScene from 27.6 to 33.6.
- For high visual difficulty queries, gains are smaller: LERF 2.5 to 4.4 and OpenScene 8.6 to 12.1.
- As the number of nouns in the query increases, all methods degrade. The LLM helps more for moderately complex expressions, but the advantage diminishes at very high complexity.

The paper attributes limited Acc@0.5 improvement to the underlying grounders' instance-segmentation and bounding-box quality. If the visual tool proposes an imprecise box, the LLM cannot fix the geometry.

## Limitations

The paper explicitly names cost and latency as limitations. GPT-based reasoning is computationally expensive and slow, which is a bottleneck for resource-constrained or real-time robots.

The method is also bounded by tool quality. If OpenScene or LERF returns noisy candidates, too-large boxes, or missed instances, the LLM can only reason over flawed evidence. High visual difficulty with multiple same-class distractors remains hard because the LLM lacks access to fine visual cues beyond the tool outputs.

## Open questions

- Can the same decomposition-and-tool loop work with faster local VLMs rather than GPT-4?
- How should a robot recover when the visual grounder misses the true object entirely?
- Can 3D grounding be integrated into online navigation memory, instead of running as a standalone query solver?

## My take

LLM-Grounder is useful because it isolates a common failure mode of CLIP-style open-vocabulary systems: they can find words, but not always roles and relations. The paper's answer is very agentic: keep the perceptual model simple, and let an LLM decompose the sentence and reason over geometry.

For navigation, this is a grounding primitive rather than a navigation policy. It connects naturally to scene-graph and map-based systems that need to answer "which object did the human mean?" before planning a route.

## Related

- [[visual-language-maps-robot-navigation]]: VLMaps fuses language-aligned features into a spatial map for navigation. LLM-Grounder works one level lower: it uses LLM tool orchestration to ground compositional object references in 3D scenes.
- [[conceptgraphs-open-vocabulary-3d-scene-graphs]]: ConceptGraphs builds queryable open-vocabulary 3D object graphs; LLM-Grounder shows how an LLM agent can reason over target/landmark candidates when CLIP-style grounding alone ignores compositional relations.
- [[lm-nav-robotic-navigation-large-pre]]: Both use large language models as high-level agents over perception/navigation tools. LM-Nav decomposes route instructions into landmarks for navigation; LLM-Grounder decomposes referential expressions into target and landmark grounding subqueries.
- [[llm-skill-affordance-grounding]]: LLM-Grounder shares the tool-using agent pattern, but the tools are 3D visual grounders rather than robot action skills or affordance value functions.
