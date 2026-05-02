---
description: Resume sequential paper ingest from where it left off, then run fan-in when all papers are done.
argument-hint: (no arguments)
---

# /resume-ingest

Resume the sequential INIT MODE ingest pipeline. Reads `.checkpoints/init-ingest-progress.json` to find which papers are not yet done, ingests them one at a time, then runs fan-in when all are complete.

## Pre-conditions

- `.checkpoints/init-ingest-progress.json` exists with a `"papers"` list and a `"completed"` list
- All worktrees listed in the progress file exist under `/fastwork/dovo47fi/.worktrees/`
- Main branch is checked out at the wiki root

## Workflow

### Step 1 — Read progress

Read `.checkpoints/init-ingest-progress.json`. The `"completed"` array lists slugs already done. Papers remaining = all entries in `"papers"` whose slug is not in `"completed"`.

Resolve Python once:
```bash
if [ -x .venv/bin/python ]; then PY=.venv/bin/python; else PY=python3; fi
```

### Step 2 — Sequential ingest (one paper at a time)

For each remaining paper in `"papers"` order:

1. **Check if already committed** (e.g. from a prior partial run):
   ```bash
   git -C <wiki-root> log main..<branch> --oneline | wc -l
   ```
   If count > 0, add slug to `"completed"` in the progress file and skip to next.

2. **Run `/ingest` in INIT MODE** inside the worktree:
   - Working directory: `worktree` path from the progress file
   - Source: `source` path from the progress file (relative to the worktree)
   - **Skip**: `fetch_s2.py citations`, `fetch_s2.py references`, `rebuild-context-brief`, `rebuild-open-questions`, topic page creation

3. **Commit** inside the worktree:
   ```bash
   git add wiki/ && git commit -m "ingest: <slug> (INIT MODE)"
   ```

4. **Update progress file**: append slug to `"completed"` and write the file immediately before moving on — so progress survives any interruption.

### Step 3 — Fan-in (only after ALL papers in the list are complete)

Run from the wiki root on the `main` branch. Merge worktree branches in rank order from the progress file:

```bash
git merge --no-ff <branch> --no-edit
```

Then rebuild:
```bash
$PY tools/research_wiki.py dedup-edges wiki/
$PY tools/research_wiki.py rebuild-index wiki/
$PY tools/research_wiki.py rebuild-context-brief wiki/
$PY tools/research_wiki.py rebuild-open-questions wiki/
$PY tools/lint.py --wiki-dir wiki/ --fix
```

Clean up worktrees and branches for each paper:
```bash
git worktree remove <worktree-path> --force
git branch -d <branch>
```

Log and commit:
```bash
$PY tools/research_wiki.py log wiki/ "/init: fan-in complete — $(total) papers ingested"
git add wiki/ && git commit -m "init: fan-in complete — $(total) papers ingested"
```

## Rate limit handling

If a rate limit is hit mid-run, the progress file already reflects what was completed. Simply invoke `/resume-ingest` again after the limit resets — it picks up exactly where it stopped.

## Progress file format

```json
{
  "completed": ["slug1", "slug2"],
  "papers": [
    {
      "rank": 1,
      "slug": "example-paper-slug",
      "branch": "init-main-01-example-paper-slug",
      "worktree": "/fastwork/dovo47fi/.worktrees/init-main-01-example-paper-slug",
      "source": "raw/tmp/papers/papers-example-paper-slug.tex"
    }
  ]
}
```
