#!/usr/bin/env python3
"""Download 34 VLN papers from arXiv for sequential ingest."""

import json
import os
import sys
import urllib.request
import time
from pathlib import Path
from datetime import datetime
from urllib.error import HTTPError, URLError

WIKI_ROOT = Path("/fastwork/dovo47fi/OmegaWiki")
CHECKPOINT_PATH = WIKI_ROOT / ".checkpoints" / "discovery-papers-2026.json"
RAW_DISCOVERED = WIKI_ROOT / "raw" / "discovered"
RAW_DISCOVERED.mkdir(parents=True, exist_ok=True)

def download_paper(arxiv_id, retries=3):
    """Download a paper PDF from arXiv with retry logic."""
    dest = RAW_DISCOVERED / f"{arxiv_id}.pdf"

    if dest.exists():
        print(f"  Already cached: {arxiv_id}.pdf ({dest.stat().st_size / 1024 / 1024:.1f} MB)")
        return True

    url = f"https://arxiv.org/pdf/{arxiv_id}.pdf"

    for attempt in range(retries):
        try:
            print(f"  Downloading {arxiv_id} (attempt {attempt + 1}/{retries})...")
            # Add headers to avoid bot detection
            req = urllib.request.Request(
                url,
                headers={'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36'}
            )
            with urllib.request.urlopen(req, timeout=30) as response:
                data = response.read()
                with open(dest, 'wb') as f:
                    f.write(data)
                print(f"  Downloaded: {arxiv_id}.pdf ({len(data) / 1024 / 1024:.1f} MB)")
                return True
        except HTTPError as e:
            if e.code == 429:  # Too Many Requests
                wait = min(2 ** attempt, 60)
                print(f"  Rate limited (429). Waiting {wait}s before retry...")
                time.sleep(wait)
            elif e.code == 404:
                print(f"  ERROR: Paper not found (404)")
                return False
            else:
                print(f"  HTTP error {e.code}, retrying...")
                time.sleep(1 + attempt)
        except (URLError, TimeoutError) as e:
            print(f"  Connection error: {e}, retrying...")
            time.sleep(1 + attempt)
        except Exception as e:
            print(f"  Unexpected error: {e}")
            return False

    print(f"  FAILED after {retries} attempts")
    return False

def main():
    with open(CHECKPOINT_PATH) as f:
        data = json.load(f)

    papers = data.get("papers", [])
    total = len(papers)

    stats = {"downloaded": 0, "cached": 0, "failed": 0}
    failed = []

    print(f"\nDownloading {total} VLN papers from arXiv")
    print("=" * 70)

    for idx, paper in enumerate(papers, 1):
        rank = paper.get("rank", idx)
        title = paper.get("title", "Unknown")[:50]
        arxiv_id = paper.get("arxiv", "")

        print(f"\n[{datetime.now().strftime('%H:%M:%S')}] [{idx}/{total}] {title}")

        if not arxiv_id:
            print(f"  ERROR: No arXiv ID")
            stats["failed"] += 1
            failed.append(f"Rank {rank}: No arxiv ID")
            continue

        dest = RAW_DISCOVERED / f"{arxiv_id}.pdf"
        if dest.exists():
            stats["cached"] += 1
        else:
            if download_paper(arxiv_id):
                stats["downloaded"] += 1
            else:
                stats["failed"] += 1
                failed.append(f"Rank {rank}: {title}")

        # Small delay between downloads to be friendly to arXiv
        if idx < total:
            time.sleep(2)

    # Final report
    print("\n" + "=" * 70)
    print("DOWNLOAD SUMMARY")
    print("=" * 70)
    print(f"Total papers: {total}")
    print(f"Downloaded: {stats['downloaded']}")
    print(f"Already cached: {stats['cached']}")
    print(f"Failed: {stats['failed']}")
    print(f"Success rate: {(stats['downloaded'] + stats['cached']) / total * 100:.1f}%")

    if failed:
        print(f"\nFailed papers:")
        for f in failed:
            print(f"  - {f}")

    print(f"\nPapers saved to: {RAW_DISCOVERED}")
    print("Ready for sequential ingest using /ingest skill")

    return 0 if stats['failed'] == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
