#!/usr/bin/env python3
"""Update paper frontmatter citation counts from Semantic Scholar.

The script prefers stable identifiers already present in frontmatter:
ARXIV:<id>, DOI:<doi>, or Semantic Scholar paperId. Papers without an
identifier are optionally searched by title and only accepted when the title
matches after normalization.
"""

from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import sys
import time
from pathlib import Path

import requests


BASE_URL = "https://api.semanticscholar.org/graph/v1"
FIELDS = "paperId,title,year,citationCount,venue,externalIds,url"


def parse_frontmatter(text: str) -> tuple[dict[str, str], list[str], int] | None:
    if not text.startswith("---\n"):
        return None
    end = text.find("\n---\n", 4)
    if end < 0:
        return None
    lines = text[4:end].splitlines()
    data: dict[str, str] = {}
    for line in lines:
        match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", line)
        if not match:
            continue
        key, raw_value = match.groups()
        value = raw_value.strip()
        if value.startswith('"') and value.endswith('"'):
            value = value[1:-1]
        data[key] = value
    return data, lines, end + len("\n---\n")


def normalize_title(title: str) -> str:
    title = title.lower()
    title = re.sub(r"[^a-z0-9]+", " ", title)
    return " ".join(title.split())


def bare_arxiv(value: str) -> str:
    value = value.strip().strip('"')
    value = value.removeprefix("ARXIV:").removeprefix("arxiv:")
    return re.sub(r"v\d+$", "", value)


def identifier_for(meta: dict[str, str]) -> str | None:
    s2_id = meta.get("s2_id", "").strip()
    if s2_id:
        return s2_id
    arxiv = meta.get("arxiv", "").strip()
    if arxiv:
        return f"ARXIV:{bare_arxiv(arxiv)}"
    doi = meta.get("doi", "").strip()
    if doi:
        return f"DOI:{doi}"
    return None


def request_json(
    session: requests.Session,
    method: str,
    endpoint: str,
    *,
    params: dict | None = None,
    payload: dict | None = None,
    retries: int = 4,
) -> dict:
    url = f"{BASE_URL}{endpoint}"
    for attempt in range(retries):
        response = session.request(method, url, params=params, json=payload, timeout=45)
        if response.status_code == 429:
            wait = max(2.0, float(response.headers.get("Retry-After", "2")))
            print(f"rate limited; waiting {wait:.1f}s", file=sys.stderr)
            time.sleep(wait)
            continue
        response.raise_for_status()
        return response.json()
    raise RuntimeError(f"Semantic Scholar rate limited after {retries} retries: {endpoint}")


def batch_fetch(session: requests.Session, ids: list[str]) -> dict[str, dict]:
    if not ids:
        return {}
    data = request_json(
        session,
        "POST",
        "/paper/batch",
        params={"fields": FIELDS},
        payload={"ids": ids},
    )
    results: dict[str, dict] = {}
    for ident, paper in zip(ids, data):
        if paper:
            results[ident] = paper
    return results


def search_title(session: requests.Session, title: str) -> dict | None:
    data = request_json(
        session,
        "GET",
        "/paper/search",
        params={"query": title, "limit": 3, "fields": FIELDS},
    )
    expected = normalize_title(title)
    for paper in data.get("data", []):
        if normalize_title(paper.get("title", "")) == expected:
            return paper
    return None


def set_scalar(lines: list[str], key: str, value: str, *, quote: bool = False) -> None:
    rendered = f'{key}: "{value}"' if quote else f"{key}: {value}"
    for index, line in enumerate(lines):
        if re.match(rf"^{re.escape(key)}\s*:", line):
            lines[index] = rendered
            return

    anchors = ["s2_id", "year", "venue", "title"]
    insert_at = len(lines)
    for anchor in anchors:
        for index, line in enumerate(lines):
            if re.match(rf"^{re.escape(anchor)}\s*:", line):
                insert_at = index + 1
                break
        if insert_at != len(lines):
            break
    lines.insert(insert_at, rendered)


def update_frontmatter(path: Path, paper: dict, checked: str) -> bool:
    text = path.read_text()
    parsed = parse_frontmatter(text)
    if not parsed:
        return False
    meta, lines, body_start = parsed
    citation_count = paper.get("citationCount")
    if citation_count is None:
        return False

    before = list(lines)
    set_scalar(lines, "citation_count", str(int(citation_count)))
    set_scalar(lines, "citation_source", "Semantic Scholar", quote=True)
    set_scalar(lines, "citation_checked", checked)
    if paper.get("paperId"):
        current_s2 = meta.get("s2_id", "").strip()
        if not current_s2:
            set_scalar(lines, "s2_id", paper["paperId"], quote=True)

    if lines == before:
        return False
    new_text = "---\n" + "\n".join(lines) + "\n---\n" + text[body_start:]
    path.write_text(new_text)
    return True


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--papers", default="wiki/papers")
    parser.add_argument("--key-from-stdin", action="store_true")
    parser.add_argument("--search-missing", action="store_true")
    parser.add_argument("--limit", type=int, default=0)
    args = parser.parse_args()

    api_key = os.environ.get("SEMANTIC_SCHOLAR_API_KEY", "")
    if args.key_from_stdin:
        api_key = sys.stdin.readline().strip()
    if not api_key:
        raise SystemExit("SEMANTIC_SCHOLAR_API_KEY is required")

    session = requests.Session()
    session.headers.update({"x-api-key": api_key})

    paper_paths = sorted(Path(args.papers).glob("*.md"))
    if args.limit:
        paper_paths = paper_paths[: args.limit]

    identified: list[tuple[Path, dict[str, str], str]] = []
    missing: list[tuple[Path, dict[str, str]]] = []
    for path in paper_paths:
        parsed = parse_frontmatter(path.read_text())
        if not parsed:
            continue
        meta, _, _ = parsed
        ident = identifier_for(meta)
        if ident:
            identified.append((path, meta, ident))
        else:
            missing.append((path, meta))

    checked = dt.date.today().isoformat()
    by_identifier: dict[str, dict] = {}
    batch_size = 100
    unique_ids = sorted({ident for _, _, ident in identified})
    for start in range(0, len(unique_ids), batch_size):
        batch = unique_ids[start : start + batch_size]
        by_identifier.update(batch_fetch(session, batch))
        time.sleep(1.05)

    updated = 0
    unresolved: list[str] = []
    for path, _, ident in identified:
        paper = by_identifier.get(ident)
        if not paper:
            unresolved.append(path.name)
            continue
        if update_frontmatter(path, paper, checked):
            updated += 1

    searched = 0
    if args.search_missing:
        for path, meta in missing:
            title = meta.get("title", "").strip()
            if not title:
                unresolved.append(path.name)
                continue
            paper = search_title(session, title)
            searched += 1
            if not paper:
                unresolved.append(path.name)
                time.sleep(1.05)
                continue
            if update_frontmatter(path, paper, checked):
                updated += 1
            time.sleep(1.05)
    else:
        unresolved.extend(path.name for path, _ in missing)

    summary = {
        "papers_seen": len(paper_paths),
        "identified": len(identified),
        "title_searches": searched,
        "updated_files": updated,
        "unresolved": unresolved,
    }
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
