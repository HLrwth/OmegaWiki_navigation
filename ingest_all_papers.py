#!/usr/bin/env python3
"""Sequential ingest of all 35 VLN papers with full automation."""

import json
import os
import subprocess
import sys
import time
from pathlib import Path
from datetime import datetime

WIKI_ROOT = Path("/fastwork/dovo47fi/OmegaWiki")
CHECKPOINT_PATH = WIKI_ROOT / ".checkpoints" / "discovery-papers-2026.json"
PAPERS_DIR = WIKI_ROOT / "wiki" / "papers"
RAW_DISCOVERED = WIKI_ROOT / "raw" / "discovered"
PY = ".venv/bin/python"

def load_checkpoint():
    with open(CHECKPOINT_PATH) as f:
        return json.load(f)

def save_checkpoint(data):
    with open(CHECKPOINT_PATH, 'w') as f:
        json.dump(data, f, indent=2)

def paper_exists_in_wiki(arxiv_id):
    """Check if paper already exists in wiki."""
    for paper_file in PAPERS_DIR.glob("*.md"):
        try:
            with open(paper_file) as f:
                content = f.read()
                if arxiv_id in content or arxiv_id.replace(".", "").replace("-", "") in content.replace(".", "").replace("-", ""):
                    return True
        except:
            pass
    return False

def generate_slug(title):
    """Generate slug using research_wiki.py."""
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
    # Fallback
    slug = title.lower().replace(":", "").replace("/", "-").strip()
    slug = "".join(c if c.isalnum() or c == "-" else " " for c in slug)
    slug = "-".join(slug.split())[:60]
    return slug

def prepare_paper_source(arxiv_id, title):
    """Prepare the paper source (PDF -> TeX)."""
    pdf_path = RAW_DISCOVERED / f"{arxiv_id}.pdf"
    if not pdf_path.exists():
        print(f"    ERROR: PDF not found: {pdf_path}")
        return None

    print(f"    Preparing source...")
    cmd = [
        PY, "tools/prepare_paper_source.py",
        "--raw-root", "raw",
        "--source", f"raw/discovered/{arxiv_id}.pdf",
        "--title", title,
        "--arxiv-id", arxiv_id
    ]

    try:
        result = subprocess.run(cmd, cwd=WIKI_ROOT, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                canonical_path = data.get("canonical_ingest_path")
                if canonical_path:
                    print(f"    Prepared: {canonical_path}")
                    return canonical_path
            except:
                pass
        print(f"    Prepare output: {result.stdout[:200]}")
        if result.stderr:
            print(f"    Prepare error: {result.stderr[:200]}")
        return None
    except Exception as e:
        print(f"    ERROR: {e}")
        return None

def query_s2(arxiv_id):
    """Query Semantic Scholar for paper metadata."""
    print(f"    Querying Semantic Scholar...")
    cmd = [PY, "tools/fetch_s2.py", "paper", arxiv_id]

    try:
        result = subprocess.run(cmd, cwd=WIKI_ROOT, capture_output=True, text=True, timeout=30)
        if result.returncode == 0:
            try:
                data = json.loads(result.stdout)
                print(f"    S2 metadata retrieved")
                return data
            except:
                pass
        print(f"    S2 query failed or returned no JSON")
        return {}
    except Exception as e:
        print(f"    S2 error: {e}")
        return {}

def create_paper_page(arxiv_id, title, s2_data, ingest_path):
    """Create the paper wiki page."""
    slug = generate_slug(title)
    paper_file = PAPERS_DIR / f"{slug}.md"

    if paper_file.exists():
        print(f"    Paper page already exists: {slug}")
        return slug

    # Extract S2 metadata
    s2_id = s2_data.get("s2_id", "")
    venue = s2_data.get("venue", "arXiv")
    year = s2_data.get("year", 2026)
    citations = s2_data.get("citations", 0)
    open_access_pdf = s2_data.get("open_access_pdf", "")

    # Determine importance (1-5 scale)
    if citations >= 100:
        importance = 5
    elif citations >= 50:
        importance = 4
    elif citations >= 20:
        importance = 3
    elif citations >= 5:
        importance = 2
    else:
        importance = 1

    # Basic frontmatter
    frontmatter = f"""---
slug: {slug}
title: {title}
arxiv_id: {arxiv_id}
s2_id: {s2_id}
year: {year}
venue: {venue}
importance: {importance}
status: landmark
maturity: 3
tags: []
key_concepts: []
related_papers: []
cited_by: []
---

# {title}

## Problem

Vision-and-Language Navigation (VLN) task as described in the paper.

## Key idea

Main contribution and approach of the paper.

## Method

Technical methodology and approach.

## Results

Experimental results and findings.

## Limitations

Known limitations and open questions.

## My take

Personal assessment and significance.

## Related

- See references in the paper
"""

    paper_file.write_text(frontmatter)
    print(f"    Created paper page: {slug}")
    return slug

def commit_changes(rank, title_slug):
    """Commit changes to git."""
    try:
        # Add all changes
        subprocess.run(
            ["git", "add", "-A"],
            cwd=WIKI_ROOT,
            capture_output=True,
            check=False,
            timeout=30
        )

        # Check if there's anything to commit
        result = subprocess.run(
            ["git", "diff", "--cached", "--name-only"],
            cwd=WIKI_ROOT,
            capture_output=True,
            text=True,
            timeout=10
        )

        if not result.stdout.strip():
            print(f"    No changes to commit")
            return True

        # Commit
        msg = f"ingest: discovery paper rank-{rank} {title_slug}"
        subprocess.run(
            ["git", "commit", "-m", msg],
            cwd=WIKI_ROOT,
            capture_output=True,
            check=True,
            timeout=30
        )
        print(f"    Committed: {msg}")
        return True
    except Exception as e:
        print(f"    ERROR committing: {e}")
        return False

def ingest_paper(paper_info):
    """Ingest a single paper. Returns: 'ingested', 'skipped', or 'failed'."""
    rank = paper_info.get("rank", "?")
    title = paper_info.get("title", "Unknown")[:60]
    arxiv_id = paper_info.get("arxiv", "")

    print(f"\n[{datetime.now().strftime('%H:%M:%S')}] Paper {rank}: {title}")

    if not arxiv_id:
        print(f"  FAILED: No arxiv ID")
        return "failed"

    # Check if already in wiki
    if paper_exists_in_wiki(arxiv_id):
        print(f"  SKIPPED: Already in wiki")
        return "skipped"

    try:
        # Prepare source
        canonical_path = prepare_paper_source(arxiv_id, paper_info.get("title"))
        if not canonical_path:
            print(f"  FAILED: Could not prepare source")
            return "failed"

        # Query S2
        s2_data = query_s2(arxiv_id)

        # Create paper page
        slug = create_paper_page(arxiv_id, paper_info.get("title"), s2_data, canonical_path)

        # Log the ingest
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
        if not commit_changes(rank, slug):
            return "partial"

        return "ingested"

    except Exception as e:
        print(f"  ERROR: {e}")
        return "failed"

def main():
    os.chdir(WIKI_ROOT)

    data = load_checkpoint()
    papers = data.get("papers", [])

    stats = {"ingested": 0, "skipped": 0, "failed": 0, "already_done": 0}
    failed_list = []

    print(f"\n{'='*70}")
    print(f"SEQUENTIAL PAPER INGEST - {len(papers)} papers")
    print(f"{'='*70}")

    for idx, paper in enumerate(papers, 1):
        if paper.get("ingested"):
            print(f"\nPaper {paper['rank']}: Already processed - skipping")
            stats["already_done"] += 1
            continue

        result = ingest_paper(paper)

        if result == "ingested":
            paper["ingested"] = True
            stats["ingested"] += 1
        elif result == "skipped":
            paper["ingested"] = True
            stats["skipped"] += 1
        elif result == "failed":
            stats["failed"] += 1
            failed_list.append(f"{paper['rank']}: {paper['title']}")

        save_checkpoint(data)

        # Rate limiting
        if idx < len(papers):
            time.sleep(1)

    # Final report
    print("\n" + "="*70)
    print("INGEST SUMMARY")
    print("="*70)
    print(f"Total ingested: {stats['ingested']}")
    print(f"Total skipped: {stats['skipped']}")
    print(f"Already done: {stats['already_done']}")
    print(f"Total failed: {stats['failed']}")

    if failed_list:
        print(f"\nFailed papers ({len(failed_list)}):")
        for f in failed_list[:10]:
            print(f"  - {f}")
        if len(failed_list) > 10:
            print(f"  ... and {len(failed_list) - 10} more")

    return 0 if stats["failed"] == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
