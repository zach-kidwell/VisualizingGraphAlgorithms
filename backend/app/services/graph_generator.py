from __future__ import annotations

import math
import random

from app.models.graph import Edge, Graph, GraphGenerationConfig, Node


def generate_graph(config: GraphGenerationConfig) -> Graph:
    rng = random.Random(config.seed)
    if config.graph_type == "grid":
        return _generate_grid(config, rng)
    return _generate_random(config, rng)


def _edge_weight(config: GraphGenerationConfig, rng: random.Random) -> float:
    if not config.weighted:
        return 1
    return rng.randint(config.min_weight, max(config.min_weight, config.max_weight))


def _generate_random(config: GraphGenerationConfig, rng: random.Random) -> Graph:
    radius = 260
    nodes: list[Node] = []
    for index in range(config.node_count):
        angle = (2 * math.pi * index) / config.node_count
        jitter_x = rng.uniform(-35, 35)
        jitter_y = rng.uniform(-35, 35)
        nodes.append(
            Node(
                id=f"N{index}",
                label=f"N{index}",
                x=radius * math.cos(angle) + jitter_x,
                y=radius * math.sin(angle) + jitter_y,
            )
        )

    edges: list[Edge] = []
    existing: set[tuple[str, str]] = set()
    for source_index in range(config.node_count):
        for target_index in range(config.node_count):
            if source_index == target_index:
                continue
            if not config.directed and target_index <= source_index:
                continue
            if rng.random() > config.edge_density:
                continue
            source = f"N{source_index}"
            target = f"N{target_index}"
            key = (source, target) if config.directed else tuple(sorted((source, target)))
            if key in existing:
                continue
            existing.add(key)
            edges.append(
                Edge(
                    id=f"E{len(edges)}",
                    source=source,
                    target=target,
                    weight=_edge_weight(config, rng),
                    directed=config.directed,
                )
            )

    # Keep random graphs useful by ensuring at least a connected backbone.
    for index in range(config.node_count - 1):
        source, target = f"N{index}", f"N{index + 1}"
        key = (source, target) if config.directed else tuple(sorted((source, target)))
        if key not in existing:
            existing.add(key)
            edges.append(
                Edge(
                    id=f"E{len(edges)}",
                    source=source,
                    target=target,
                    weight=_edge_weight(config, rng),
                    directed=config.directed,
                )
            )

    return Graph(nodes=nodes, edges=edges, directed=config.directed, weighted=config.weighted)


def _generate_grid(config: GraphGenerationConfig, rng: random.Random) -> Graph:
    nodes: list[Node] = []
    blocked: set[tuple[int, int]] = set()
    rows, cols = config.grid_rows, config.grid_cols
    for row in range(rows):
        for col in range(cols):
            if (row, col) in {(0, 0), (rows - 1, cols - 1)}:
                continue
            if rng.random() < config.wall_density:
                blocked.add((row, col))

    for row in range(rows):
        for col in range(cols):
            if (row, col) in blocked:
                continue
            node_id = f"R{row}C{col}"
            nodes.append(Node(id=node_id, label=node_id, x=col * 90, y=row * 90))

    node_ids = {node.id for node in nodes}
    edges: list[Edge] = []
    for row in range(rows):
        for col in range(cols):
            source = f"R{row}C{col}"
            if source not in node_ids:
                continue
            for d_row, d_col in [(1, 0), (0, 1)]:
                target = f"R{row + d_row}C{col + d_col}"
                if target in node_ids:
                    edges.append(
                        Edge(
                            id=f"E{len(edges)}",
                            source=source,
                            target=target,
                            weight=_edge_weight(config, rng),
                            directed=False,
                        )
                    )

    return Graph(nodes=nodes, edges=edges, directed=False, weighted=config.weighted, graph_type="grid")
