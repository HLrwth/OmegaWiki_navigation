#!/usr/bin/env python3
"""
Enhanced VLN Knowledge Graph Visualization with Topic Clustering
Groups papers by research topic and positions them closer together
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import networkx as nx

# Topic color palette
TOPIC_COLORS = {
    "Foundation Models": "#FF6B6B",
    "Scene Graphs": "#4ECDC4",
    "LLM Reasoning": "#45B7D1",
    "Zero-Shot": "#96CEB4",
    "Topological/Mapping": "#FFEAA7",
    "Multi-Robot": "#DDA15E",
    "Benchmarks": "#BC6C25",
    "Memory": "#C9ADA7",
    "Manipulation": "#9D4EDD",
    "Robustness": "#FF006E",
    "Aerial": "#00F5FF",
    "Other": "#999999",
}

# Edge colors (from original)
EDGE_COLORS = {
    "extends": "#0066cc",
    "inspired_by": "#00aa00",
    "supports": "#ff9800",
    "supersedes": "#f44336",
    "derived_from": "#9c27b0",
    "addresses_gap": "#00bcd4",
    "contradicts": "#e91e63",
    "tested_by": "#4caf50",
}


def load_graph_with_topics():
    """Load edges and classify papers by topic"""
    G = nx.DiGraph()
    edge_file = Path("wiki/graph/edges.jsonl")
    papers_dir = Path("wiki/papers")

    if not edge_file.exists():
        print(f"Error: {edge_file} not found")
        sys.exit(1)

    # First pass: load edges
    edges_by_type = defaultdict(int)
    with open(edge_file) as f:
        for line in f:
            edge = json.loads(line)
            G.add_edge(
                edge["from"],
                edge["to"],
                type=edge["type"],
                evidence=edge.get("evidence", ""),
            )
            edges_by_type[edge["type"]] += 1

    # Second pass: classify papers by topic
    paper_topics = defaultdict(list)
    for paper in papers_dir.glob("*.md"):
        with open(paper) as f:
            content = f.read()

            # Extract slug
            slug_line = [l for l in content.split("\n") if l.startswith("slug:")]
            if not slug_line:
                continue
            slug = slug_line[0].split(":", 1)[1].strip().strip('"')

            if slug not in G:
                continue

            # Categorize
            content_lower = content.lower()
            topics = []

            if "foundation model" in content_lower or "vla" in content_lower:
                topics.append("Foundation Models")
            if "scene graph" in content_lower:
                topics.append("Scene Graphs")
            if "llm" in content_lower and (
                "navigation" in content_lower or "grounding" in content_lower
            ):
                topics.append("LLM Reasoning")
            if "zero-shot" in content_lower:
                topics.append("Zero-Shot")
            if "topological" in content_lower or (
                "map" in content_lower and "navigation" in content_lower
            ):
                topics.append("Topological/Mapping")
            if "multi-robot" in content_lower or "cooperative" in content_lower:
                topics.append("Multi-Robot")
            if "benchmark" in content_lower or "dataset" in content_lower:
                topics.append("Benchmarks")
            if "memory" in content_lower or "long-term" in content_lower:
                topics.append("Memory")
            if "manipulation" in content_lower:
                topics.append("Manipulation")
            if (
                "failure" in content_lower
                or "robust" in content_lower
                or "recovery" in content_lower
            ):
                topics.append("Robustness")
            if (
                "drone" in content_lower
                or "uav" in content_lower
                or "aerial" in content_lower
            ):
                topics.append("Aerial")

            if not topics:
                topics.append("Other")

            paper_topics[slug] = topics

    print(f"Loaded {len(G.nodes())} nodes, {len(G.edges())} edges")
    print("Edge types:", dict(edges_by_type))

    return G, paper_topics


def visualize_with_topic_clustering(G, paper_topics, output_format="png"):
    """Create graph visualization with topic-based clustering"""
    print("Generating topic-clustered layout...")

    # Use spring layout but force nodes with same topics closer
    pos = nx.spring_layout(G, k=3, iterations=100, seed=42)

    # Refinement: group papers by topic and attract them
    print("Applying topic clustering forces...")

    # Calculate topic centroids
    topic_centroids = defaultdict(lambda: {"x": 0, "y": 0, "count": 0})
    for node, topics in paper_topics.items():
        if node in pos:
            primary_topic = topics[0]  # Use primary topic
            topic_centroids[primary_topic]["x"] += pos[node][0]
            topic_centroids[primary_topic]["y"] += pos[node][1]
            topic_centroids[primary_topic]["count"] += 1

    # Calculate averages
    for topic in topic_centroids:
        count = topic_centroids[topic]["count"]
        topic_centroids[topic]["x"] /= count
        topic_centroids[topic]["y"] /= count

    # Attract nodes to their topic centroid
    for node, topics in paper_topics.items():
        if node in pos:
            primary_topic = topics[0]
            centroid = topic_centroids[primary_topic]
            # Pull node 20% toward centroid to maintain edge clarity
            pos[node] = (
                pos[node][0] * 0.8 + centroid["x"] * 0.2,
                pos[node][1] * 0.8 + centroid["y"] * 0.2,
            )

    # Separate edges by type
    edge_types = defaultdict(list)
    for u, v, data in G.edges(data=True):
        edge_types[data["type"]].append((u, v))

    fig, ax = plt.subplots(figsize=(28, 20))

    # Draw nodes colored by primary topic
    node_colors = []
    node_labels = []
    for node in G.nodes():
        topics = paper_topics.get(node, ["Other"])
        primary_topic = topics[0]
        color = TOPIC_COLORS.get(primary_topic, "#999999")
        node_colors.append(color)
        node_labels.append(node)

    nx.draw_networkx_nodes(
        G, pos, node_color=node_colors, node_size=400, alpha=0.8, ax=ax
    )

    # Draw edges by type with transparency
    for edge_type, edges in edge_types.items():
        color = EDGE_COLORS.get(edge_type, "#999999")
        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=edges,
            edge_color=color,
            width=1.2,
            alpha=0.4,
            arrows=True,
            arrowsize=8,
            ax=ax,
            connectionstyle="arc3,rad=0.1",
        )

    # Draw labels (small to reduce clutter)
    labels = {node: node.replace("-", "\n")[:15] for node in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels, font_size=5, ax=ax)

    # Create legend
    legend_elements = []

    # Topic colors
    for topic in sorted(TOPIC_COLORS.keys()):
        if topic in [paper_topics.get(n, ["Other"])[0] for n in G.nodes()]:
            legend_elements.append(
                mpatches.Patch(facecolor=TOPIC_COLORS[topic], label=f"Topic: {topic}")
            )

    # Edge colors
    legend_elements.append(mpatches.Patch(facecolor="white", label=""))
    for edge_type, color in sorted(EDGE_COLORS.items()):
        legend_elements.append(
            mpatches.Patch(facecolor=color, label=f"Edge: {edge_type}")
        )

    ax.legend(handles=legend_elements, loc="upper left", fontsize=9, ncol=1)
    ax.set_title(
        f"VLN Knowledge Graph with Topic Clustering ({len(G.nodes())} papers, {len(G.edges())} edges)",
        fontsize=18,
        fontweight="bold",
    )
    ax.axis("off")

    output_file = f"wiki/outputs/graph-visualization-topics.{output_format}"
    plt.tight_layout()
    plt.savefig(output_file, dpi=150, bbox_inches="tight", format=output_format)
    print(f"✓ Saved: {output_file}")
    plt.close()


def print_topic_summary(paper_topics):
    """Print summary of topic distribution"""
    topic_counts = defaultdict(int)
    for topics in paper_topics.values():
        for topic in topics:
            topic_counts[topic] += 1

    print("\n=== Topic Distribution ===")
    for topic, count in sorted(topic_counts.items(), key=lambda x: -x[1]):
        print(f"{topic:25} {count:3} papers")


def visualize_topic_network(paper_topics):
    """Create a meta-graph showing topic relationships"""
    print("\nGenerating topic relationship network...")

    # Create topic co-occurrence graph
    TG = nx.Graph()
    topic_pairs = defaultdict(int)

    for paper_slug, topics in paper_topics.items():
        for i, t1 in enumerate(topics):
            for t2 in topics[i + 1 :]:
                pair = tuple(sorted([t1, t2]))
                topic_pairs[pair] += 1

    # Create graph
    all_topics = set()
    for topics in paper_topics.values():
        all_topics.update(topics)

    TG.add_nodes_from(all_topics)

    for (t1, t2), count in topic_pairs.items():
        if count >= 3:  # Only show significant co-occurrences
            TG.add_edge(t1, t2, weight=count)

    # Visualize
    fig, ax = plt.subplots(figsize=(14, 10))

    pos = nx.spring_layout(TG, k=2, iterations=50, seed=42)

    # Node sizes based on paper count
    topic_counts = defaultdict(int)
    for topics in paper_topics.values():
        for topic in topics:
            topic_counts[topic] += 1

    node_sizes = [topic_counts[node] * 300 for node in TG.nodes()]
    node_colors = [TOPIC_COLORS.get(node, "#999999") for node in TG.nodes()]

    nx.draw_networkx_nodes(
        TG, pos, node_color=node_colors, node_size=node_sizes, alpha=0.8, ax=ax
    )

    # Edge widths based on co-occurrence
    edges = TG.edges()
    weights = [TG[u][v]["weight"] for u, v in edges]
    max_weight = max(weights) if weights else 1
    edge_widths = [3 * w / max_weight for w in weights]

    nx.draw_networkx_edges(
        TG, pos, width=edge_widths, alpha=0.5, ax=ax, edge_color="#555555"
    )

    nx.draw_networkx_labels(TG, pos, font_size=9, font_weight="bold", ax=ax)

    ax.set_title(
        "Topic Relationship Network\n(Node size = # papers, Edge thickness = co-occurrence count)",
        fontsize=14,
        fontweight="bold",
    )
    ax.axis("off")

    output_file = "wiki/outputs/graph-topic-relationships.png"
    plt.tight_layout()
    plt.savefig(output_file, dpi=150, bbox_inches="tight")
    print(f"✓ Saved: {output_file}")
    plt.close()


if __name__ == "__main__":
    format_choice = sys.argv[1].replace("--format ", "") if len(sys.argv) > 1 else "png"
    if format_choice not in ["pdf", "png", "svg"]:
        format_choice = "png"

    print("Loading graph with topic classification...")
    G, paper_topics = load_graph_with_topics()

    print_topic_summary(paper_topics)

    print("\nGenerating visualizations...")
    visualize_with_topic_clustering(G, paper_topics, format_choice)
    visualize_topic_network(paper_topics)

    print("\n✓ Done! Visualizations saved to wiki/outputs/")
