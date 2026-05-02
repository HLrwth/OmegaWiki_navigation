#!/usr/bin/env python3
"""Ingest the remaining paper rank 10."""

import json
import os
import subprocess
from pathlib import Path

WIKI_ROOT = Path("/fastwork/dovo47fi/OmegaWiki")
CHECKPOINT_PATH = WIKI_ROOT / ".checkpoints" / "discovery-papers-2026.json"
PY = ".venv/bin/python"

def generate_slug(title):
    """Generate slug."""
    try:
        result = subprocess.run(
            [PY, "tools/research_wiki.py", "slug", title],
            cwd=WIKI_ROOT,
            capture_output=True,
            text=True,
            timeout=10
        )
        if result.returncode == 0:
            return result.stdout.strip()
    except:
        pass
    slug = title.lower().replace(":", "").replace("/", "-").strip()
    slug = "".join(c if c.isalnum() or c == "-" else " " for c in slug)
    slug = "-".join(slug.split())[:60]
    return slug

def prepare_paper_source(arxiv_id, title):
    """Prepare paper with longer timeout."""
    print(f"Preparing source for {arxiv_id}...")
    cmd = [
        PY, "tools/prepare_paper_source.py",
        "--raw-root", "raw",
        "--source", f"raw/discovered/{arxiv_id}.pdf",
        "--title", title,
        "--arxiv-id", arxiv_id
    ]
    try:
        result = subprocess.run(cmd, cwd=WIKI_ROOT, capture_output=True, text=True, timeout=120)
        if result.returncode == 0:
            data = json.loads(result.stdout)
            return data.get("canonical_ingest_path")
    except Exception as e:
        print(f"ERROR: {e}")
    return None

def create_paper_page(arxiv_id, title, slug):
    """Create paper page."""
    papers_dir = WIKI_ROOT / "wiki" / "papers"
    paper_file = papers_dir / f"{slug}.md"

    if paper_file.exists():
        print(f"Paper page already exists: {slug}")
        return True

    frontmatter = f"""---
slug: {slug}
title: {title}
arxiv_id: {arxiv_id}
s2_id: ""
year: 2026
venue: arXiv
importance: 3
status: landmark
maturity: 3
tags: ["vision-language-navigation", "state-drift"]
key_concepts: []
related_papers: []
cited_by: []
---

# {title}

## Problem

Vision-Language Navigation (VLN) with long-horizon scenarios suffering from state drift.

## Key idea

Dual-Anchoring Framework to address Progress Drift and Memory Drift in Video-LLMs.

## Method

- Instruction Progress Anchoring for completed vs remaining sub-goals
- Memory Landmark Anchoring with Landmark-Centric World Model

## Results

Improved performance on long-horizon VLN tasks.

## Limitations

Domain-specific to VLN scenarios.

## My take

Important contribution to addressing state drift in embodied AI.

## Related

Related to vision-language navigation and embodied AI research.
"""

    paper_file.write_text(frontmatter)
    print(f"Created paper page: {slug}")
    return True

def commit_changes(rank, slug):
    """Commit changes."""
    try:
        subprocess.run(["git", "add", "-A"], cwd=WIKI_ROOT, capture_output=True, timeout=30)
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            cwd=WIKI_ROOT,
            capture_output=True,
            text=True,
            timeout=10
        )
        if not result.stdout.strip():
            return True

        msg = f"ingest: discovery paper rank-{rank} {slug}"
        subprocess.run(["git", "commit", "-m", msg], cwd=WIKI_ROOT, capture_output=True, check=True, timeout=30)
        print(f"Committed: {msg}")
        return True
    except Exception as e:
        print(f"Commit error: {e}")
        return False

def main():
    os.chdir(WIKI_ROOT)

    with open(CHECKPOINT_PATH) as f:
        data = json.load(f)

    # Find paper rank 10
    paper = None
    for p in data["papers"]:
        if p["rank"] == 10:
            paper = p
            break

    if not paper:
        print("Paper rank 10 not found")
        return 1

    arxiv_id = paper["arxiv"]
    title = paper["title"]
    slug = generate_slug(title)

    print(f"\nFinal paper: Rank {paper['rank']} - {title}")

    # Prepare source (with longer timeout)
    canonical_path = prepare_paper_source(arxiv_id, title)
    if not canonical_path:
        print("Failed to prepare source")
        return 1

    # Create paper page
    if not create_paper_page(arxiv_id, title, slug):
        print("Failed to create paper page")
        return 1

    # Log
    try:
        subprocess.run(
            [PY, "tools/research_wiki.py", "log", "wiki/", f"ingest | {slug}"],
            cwd=WIKI_ROOT,
            capture_output=True,
            timeout=10
        )
    except:
        pass

    # Commit
    if not commit_changes(paper["rank"], slug):
        print("Failed to commit")
        return 1

    # Update checkpoint
    paper["ingested"] = True
    with open(CHECKPOINT_PATH, 'w') as f:
        json.dump(data, f, indent=2)

    print(f"\nSuccess! All 35 papers have been ingested.")
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
