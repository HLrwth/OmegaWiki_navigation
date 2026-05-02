#!/usr/bin/env python3
"""
Visualize VLN knowledge graph from edges.jsonl
Usage: python3 visualize_graph.py [--format pdf|png|svg]
"""

import json
import sys
from collections import defaultdict
from pathlib import Path

import matplotlib.patches as mpatches
import matplotlib.pyplot as plt
import networkx as nx

# Colors for edge types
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


def load_graph():
    """Load edges from edges.jsonl"""
    G = nx.DiGraph()
    edge_file = Path("wiki/graph/edges.jsonl")

    if not edge_file.exists():
        print(f"Error: {edge_file} not found")
        sys.exit(1)

    with open(edge_file) as f:
        edges_by_type = defaultdict(int)
        for line in f:
            edge = json.loads(line)
            G.add_edge(
                edge["from"],
                edge["to"],
                type=edge["type"],
                evidence=edge.get("evidence", ""),
            )
            edges_by_type[edge["type"]] += 1

    print(f"Loaded {len(G.nodes())} nodes, {len(G.edges())} edges")
    print("Edge types:", dict(edges_by_type))
    return G


def visualize_full_graph(G, output_format="png"):
    """Create large detailed graph visualization"""
    print("Generating full graph layout...")

    # Use spring layout for better node distribution
    pos = nx.spring_layout(G, k=2, iterations=50, seed=42)

    # Separate edges by type
    edge_types = defaultdict(list)
    for u, v, data in G.edges(data=True):
        edge_types[data["type"]].append((u, v))

    fig, ax = plt.subplots(figsize=(24, 18))

    # Draw nodes
    node_colors = []
    for node in G.nodes():
        # Concepts are red, papers are blue
        if any(
            c in node
            for c in [
                "scene-graph",
                "navigation",
                "topological",
                "memory",
                "perception",
                "grounding",
                "modal",
                "3d-",
            ]
        ):
            node_colors.append("#ff6b6b")  # Concept nodes
        else:
            node_colors.append("#0066cc")  # Paper nodes

    nx.draw_networkx_nodes(
        G, pos, node_color=node_colors, node_size=300, alpha=0.8, ax=ax
    )

    # Draw edges by type with different colors
    for edge_type, edges in edge_types.items():
        color = EDGE_COLORS.get(edge_type, "#999999")
        nx.draw_networkx_edges(
            G,
            pos,
            edgelist=edges,
            edge_color=color,
            width=1.5,
            alpha=0.6,
            arrows=True,
            arrowsize=10,
            ax=ax,
            connectionstyle="arc3,rad=0.1",
            label=edge_type,
        )

    # Draw labels (small, sparse to avoid clutter)
    labels = {node: node.replace("-", "\n")[:20] for node in G.nodes()}
    nx.draw_networkx_labels(G, pos, labels, font_size=6, ax=ax)

    # Create legend
    legend_elements = [
        mpatches.Patch(facecolor="#0066cc", label="Papers"),
        mpatches.Patch(facecolor="#ff6b6b", label="Concepts"),
    ]
    for edge_type, color in sorted(EDGE_COLORS.items()):
        legend_elements.append(
            mpatches.Patch(facecolor=color, label=f"Edge: {edge_type}")
        )

    ax.legend(handles=legend_elements, loc="upper left", fontsize=10)
    ax.set_title(
        f"VLN Knowledge Graph ({len(G.nodes())} nodes, {len(G.edges())} edges)",
        fontsize=16,
        fontweight="bold",
    )
    ax.axis("off")

    output_file = f"wiki/outputs/graph-visualization.{output_format}"
    plt.tight_layout()
    plt.savefig(output_file, dpi=150, bbox_inches="tight", format=output_format)
    print(f"✓ Saved: {output_file}")
    plt.close()


def visualize_top_papers(G, output_format="png"):
    """Visualize subgraph of most connected papers"""
    print("Finding top 20 papers by connectivity...")

    # Find papers with most edges
    node_degrees = dict(G.degree())
    top_nodes = sorted(node_degrees.items(), key=lambda x: x[1], reverse=True)[:20]
    top_node_ids = [node for node, _ in top_nodes]

    # Create subgraph
    subgraph = G.subgraph(top_node_ids).copy()

    pos = nx.spring_layout(subgraph, k=2, iterations=50, seed=42)

    fig, ax = plt.subplots(figsize=(16, 12))

    # Draw nodes sized by degree
    node_sizes = [node_degrees[node] * 300 for node in subgraph.nodes()]
    node_colors = [
        "#ff6b6b" if "concept" in node else "#0066cc" for node in subgraph.nodes()
    ]

    nx.draw_networkx_nodes(
        subgraph, pos, node_color=node_colors, node_size=node_sizes, alpha=0.8, ax=ax
    )

    # Draw edges by type
    edge_types = defaultdict(list)
    for u, v, data in subgraph.edges(data=True):
        edge_types[data["type"]].append((u, v))

    for edge_type, edges in edge_types.items():
        color = EDGE_COLORS.get(edge_type, "#999999")
        nx.draw_networkx_edges(
            subgraph,
            pos,
            edgelist=edges,
            edge_color=color,
            width=2,
            alpha=0.7,
            arrows=True,
            arrowsize=15,
            ax=ax,
            connectionstyle="arc3,rad=0.1",
        )

    # Labels
    labels = {node: node.split("-")[0][:15] for node in subgraph.nodes()}
    nx.draw_networkx_labels(subgraph, pos, labels, font_size=8, ax=ax)

    ax.set_title(f"Top 20 Most Connected Papers", fontsize=14, fontweight="bold")
    ax.axis("off")

    output_file = f"wiki/outputs/graph-top-papers.{output_format}"
    plt.tight_layout()
    plt.savefig(output_file, dpi=150, bbox_inches="tight", format=output_format)
    print(f"✓ Saved: {output_file}")
    plt.close()


def print_graph_stats(G):
    """Print graph statistics"""
    print("\n=== Graph Statistics ===")
    print(f"Nodes: {len(G.nodes())}")
    print(f"Edges: {len(G.edges())}")
    print(f"Density: {nx.density(G):.3f}")
    print(f"Average degree: {sum(dict(G.degree()).values()) / len(G.nodes()):.2f}")

    # Top nodes by connectivity
    top_nodes = sorted(G.degree(), key=lambda x: x[1], reverse=True)[:10]
    print("\nTop 10 most connected papers:")
    for node, degree in top_nodes:
        print(f"  {node}: {degree} connections")


if __name__ == "__main__":
    format_choice = sys.argv[1].replace("--format ", "") if len(sys.argv) > 1 else "png"
    if format_choice not in ["pdf", "png", "svg"]:
        format_choice = "png"

    print("Loading graph from wiki/graph/edges.jsonl...")
    G = load_graph()

    print_graph_stats(G)

    print("\nGenerating visualizations...")
    visualize_full_graph(G, format_choice)
    visualize_top_papers(G, format_choice)

    print("\n✓ Done! Visualizations saved to wiki/outputs/")
