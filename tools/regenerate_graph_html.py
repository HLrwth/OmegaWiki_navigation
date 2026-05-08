#!/usr/bin/env python3
"""Regenerate wiki/outputs/graph-visualization.html from current wiki state.

Reads wiki/papers/*.md frontmatter and wiki/graph/edges.jsonl, classifies papers
by topic via keyword matching, computes a topic-clustered spring layout, and
writes a fresh interactive HTML keeping the existing rendering JS unchanged.
"""

import json
import re
import sys
from collections import defaultdict
from pathlib import Path

import networkx as nx

ROOT = Path(__file__).resolve().parent.parent
PAPERS = ROOT / "wiki" / "papers"
EDGES_FILE = ROOT / "wiki" / "graph" / "edges.jsonl"
HTML_OUT = ROOT / "wiki" / "outputs" / "graph-visualization.html"

TOPIC_COLORS = {
    "Foundation Models": "#FF6B6B",
    "Scene Graphs": "#4ECDC4",
    "LLM Reasoning": "#45B7D1",
    "Zero-Shot": "#96CEB4",
    "Topological/Map": "#F0D060",
    "Benchmarks": "#BC6C25",
    "Other": "#888888",
}

EDGE_COLORS = {
    "extends": "#4488ff",
    "inspired_by": "#44bb44",
    "supports": "#ffaa00",
    "supersedes": "#ff4444",
    "derived_from": "#aa44ff",
    "addresses_gap": "#00ccdd",
    "contradicts": "#ff0077",
    "tested_by": "#66cc66",
}


def parse_frontmatter(text):
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---\n", 4)
    if end < 0:
        return {}
    fm = {}
    for line in text[4:end].split("\n"):
        m = re.match(r"^([a-zA-Z_]+):\s*(.*)$", line)
        if m:
            key, val = m.group(1), m.group(2).strip()
            if val.startswith('"') and val.endswith('"'):
                val = val[1:-1]
            fm[key] = val
    return fm


def classify_topic(text_lower, slug=""):
    # Explicit overrides for the topological-graph lineage. These papers all
    # mention "foundation model" in context but their primary contribution is
    # the topological-graph paradigm — classify accordingly.
    TOPO_OVERRIDES = {
        "semi-parametric-topological-memory-navigation",
        "ving-learning-open-world-navigation-visual",
        "rapid-exploration-open-world-navigation-latent",
        "viking-vision-based-kilometer-scale-navigation",
    }
    if slug in TOPO_OVERRIDES:
        return "Topological/Map"
    if "foundation model" in text_lower or "vla" in text_lower:
        return "Foundation Models"
    if "scene graph" in text_lower or "3d scene graph" in text_lower:
        return "Scene Graphs"
    if "llm" in text_lower and ("navigation" in text_lower or "grounding" in text_lower or "planning" in text_lower):
        return "LLM Reasoning"
    if "zero-shot" in text_lower:
        return "Zero-Shot"
    if "topological" in text_lower:
        return "Topological/Map"
    if "benchmark" in text_lower or "dataset" in text_lower:
        return "Benchmarks"
    return "Other"


def main():
    G = nx.DiGraph()
    edges_raw = []
    with open(EDGES_FILE) as f:
        for line in f:
            e = json.loads(line)
            edges_raw.append(e)

    paper_meta = {}
    paper_slugs = set()
    for path in PAPERS.glob("*.md"):
        text = path.read_text()
        fm = parse_frontmatter(text)
        slug = fm.get("slug", "").strip().strip('"') or path.stem
        paper_slugs.add(slug)
        try:
            imp = int(fm.get("importance", "1"))
        except ValueError:
            imp = 1
        topic = classify_topic(text.lower(), slug)
        title = fm.get("title", path.stem).strip().strip('"')
        if len(title) > 60:
            title = title[:60]
        paper_meta[slug] = {"topic": topic, "imp": imp, "title": title}

    # Only keep paper-to-paper edges (filter out edges to concepts/claims)
    paper_edges = [e for e in edges_raw if e["from"] in paper_slugs and e["to"] in paper_slugs]

    # Build directed graph for layout
    for slug in paper_slugs:
        G.add_node(slug)
    for e in paper_edges:
        G.add_edge(e["from"], e["to"], type=e["type"])

    # Connection counts (degree, both directions)
    conn_counts = {n: G.degree(n) for n in G.nodes()}

    # Spring layout
    pos = nx.spring_layout(G, k=1.5, iterations=200, seed=42)

    # Topic-cluster pull: pull each node toward the centroid of its topic
    topic_centroids = defaultdict(lambda: {"x": 0.0, "y": 0.0, "n": 0})
    for slug, p in pos.items():
        t = paper_meta.get(slug, {}).get("topic", "Other")
        topic_centroids[t]["x"] += p[0]
        topic_centroids[t]["y"] += p[1]
        topic_centroids[t]["n"] += 1
    for t, c in topic_centroids.items():
        if c["n"]:
            c["x"] /= c["n"]
            c["y"] /= c["n"]

    pull = 0.25
    for slug in pos:
        t = paper_meta.get(slug, {}).get("topic", "Other")
        c = topic_centroids[t]
        x, y = pos[slug]
        pos[slug] = (x * (1 - pull) + c["x"] * pull, y * (1 - pull) + c["y"] * pull)

    # Project to canvas coordinates: 60..1080 wide, 60..740 tall
    xs = [p[0] for p in pos.values()]
    ys = [p[1] for p in pos.values()]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    PAD = 60
    CW, CH = 1080, 740

    def project(p):
        x, y = p
        sx = PAD + (x - minx) / max(maxx - minx, 1e-9) * (CW - 2 * PAD)
        sy = PAD + (y - miny) / max(maxy - miny, 1e-9) * (CH - 2 * PAD)
        return round(sx, 1), round(sy, 1)

    # Radius by importance: 1→8, 3→14, 4→17, 5→20
    R_BY_IMP = {1: 8, 2: 11, 3: 14, 4: 17, 5: 20}

    # Filter: drop importance-1 isolated nodes (placeholder/landmark stubs that
    # have no connections — they pollute the canvas without adding signal).
    # Keep all importance >= 3 papers regardless of connectivity, and any
    # importance-1/2 paper that has at least one edge.
    visible_slugs = set()
    for slug, meta in paper_meta.items():
        if meta["imp"] >= 3 or conn_counts.get(slug, 0) > 0:
            visible_slugs.add(slug)

    # Build NODES
    nodes = []
    for slug in sorted(visible_slugs):
        meta = paper_meta[slug]
        if slug not in pos:
            continue
        x, y = project(pos[slug])
        topic = meta["topic"]
        nodes.append({
            "id": slug,
            "x": x,
            "y": y,
            "r": R_BY_IMP.get(meta["imp"], 8),
            "color": TOPIC_COLORS[topic],
            "topic": topic,
            "imp": meta["imp"],
            "conn": conn_counts.get(slug, 0),
            "title": meta["title"],
        })

    # Build EDGES — only those between visible nodes
    edges_out = []
    for e in paper_edges:
        if e["from"] in visible_slugs and e["to"] in visible_slugs:
            edges_out.append({
                "from": e["from"],
                "to": e["to"],
                "color": EDGE_COLORS.get(e["type"], "#666"),
                "type": e["type"],
            })

    # Compose output: style/markup + script + data + rendering JS (unchanged)
    src = HTML_OUT.read_text().split("\n")

    # Find the line indices of the 4 const declarations
    nodes_line = next(i for i, l in enumerate(src) if l.startswith("const NODES="))
    edges_line = next(i for i, l in enumerate(src) if l.startswith("const EDGES="))
    topic_line = next(i for i, l in enumerate(src) if l.startswith("const TOPIC_COLORS="))
    edge_color_line = next(i for i, l in enumerate(src) if l.startswith("const EDGE_COLORS="))

    src[nodes_line] = "const NODES=" + json.dumps(nodes) + ";"
    src[edges_line] = "const EDGES=" + json.dumps(edges_out) + ";"
    src[topic_line] = "const TOPIC_COLORS=" + json.dumps(TOPIC_COLORS) + ";"
    src[edge_color_line] = "const EDGE_COLORS=" + json.dumps(EDGE_COLORS) + ";"

    HTML_OUT.write_text("\n".join(src))

    # Stats
    isolated = sum(1 for n in nodes if n["conn"] == 0)
    by_topic = defaultdict(int)
    for n in nodes:
        by_topic[n["topic"]] += 1
    print(f"Wrote {HTML_OUT.relative_to(ROOT)}")
    print(f"  nodes: {len(nodes)}  edges: {len(edges_out)}  isolated nodes: {isolated}")
    print("  by topic:")
    for t in sorted(by_topic, key=lambda k: -by_topic[k]):
        print(f"    {t:22s} {by_topic[t]:3d}")


if __name__ == "__main__":
    main()
