---
name: edit
description: Add or remove raw sources, or update wiki content, per user request
argument-hint: "[request]"
---

# /edit

> Add or remove raw sources, or update wiki content, per user request.

## Trigger

User manual: `/edit <user request>`

## Inputs

User request, for example:
- "Download this paper to raw/papers/"
- "Delete raw/papers/xxx.pdf"
- "Update the SOTA tracker in topics/efficient-llm-adaptation"
- "Add a new variant to concepts/lora"

## Outputs

Updated wiki files, `index.md`, `log.md`

## Steps

### STEP 1: Parse User Intent

1. **Add raw sources**:
   - If the user provides a local path: copy to the corresponding directory under `raw/`
   - If the user provides an arXiv URL: download to `raw/papers/`
   - If the user provides a web URL: fetch content with markdownify and save to `raw/web/`
2. **Delete raw sources**:
   - Confirm then execute deletion
3. **Update wiki**:
   - Read the relevant pages and modify content per user instructions
   - For requests that expand or repair an existing paper summary, read the paper source when available and check whether it explicitly mentions papers already in `wiki/papers/`

### STEP 2: Execute Updates

1. Newly added raw sources can later be incorporated into the wiki via `/ingest`
2. Direct wiki modifications: update the specified fields/content in specific pages per user instructions
3. When writing forward links, simultaneously write reverse links
4. When expanding a paper summary, if the source paper mentions/cites existing wiki papers with a meaningful relationship, add a human-readable connection/difference note under `## Related` or `### Connections to existing wiki papers`. Also add/update the corresponding paper-to-paper graph edge via `tools/research_wiki.py add-edge` when the relationship fits `extends`, `inspired_by`, `supersedes`, or `contradicts`. Skip graph edges for vague background citations.
5. When creating, expanding, or repairing a page in `wiki/papers/`, make the summary self-contained enough that reading the Markdown alone gives a strong understanding of the paper. Include method-level detail: problem, key mechanism, data/training/inference flow, objectives/losses, where labels or targets come from, evaluation setup, main results, limitations, and non-obvious assumptions such as embodiment/action-space normalization or controller constraints. If the current note is only a high-level abstract, expand it rather than just polishing prose.
6. When a paper uses a nonstandard objective, supervision target, architecture trick, data annotation step, or evaluation protocol, explicitly flag why it is unusual and how to interpret it. This is especially important when a formula could be mistaken for a more common pattern.
7. When editing comparison-heavy material, prefer a Markdown table when the same attributes can be compared across multiple papers, baselines, datasets, modalities, model variants, annotation sources, or ablations. Keep prose for single contrasts or when the comparison does not share stable columns.

### STEP 3: Update Navigation

1. `EDIT wiki/index.md`: update relevant entries
2. `APPEND wiki/log.md`: `## [{date}] update | {description}`

### STEP 4: Report

- List all changes made
- List paper-to-paper connection/difference notes and graph edges added, if any
- Suggest follow-up actions (e.g. ingest newly added raw sources if applicable)

## Constraints

- `raw/` is read-only for existing files (this skill may add files to `raw/`, but must not modify existing ones)
- Wiki modifications must follow template structure
- Bidirectional links must be kept in sync
- Paper-to-paper graph updates must go through `tools/research_wiki.py`; do not manually edit `wiki/graph/edges.jsonl`
