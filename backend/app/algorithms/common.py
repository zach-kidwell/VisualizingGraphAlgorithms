from __future__ import annotations

import math
import time
from collections import defaultdict
from dataclasses import dataclass, field
from heapq import heappop, heappush
from typing import Callable, Iterable

from app.models.graph import Edge, Graph
from app.models.run import AlgorithmMetrics, AlgorithmStep


@dataclass
class SearchResult:
    steps: list[AlgorithmStep]
    metrics: AlgorithmMetrics


@dataclass(order=True)
class PriorityItem:
    priority: float
    order: int
    node: str = field(compare=False)
    path: list[str] = field(compare=False)
    cost: float = field(compare=False)


def adjacency(graph: Graph) -> dict[str, list[tuple[str, Edge]]]:
    result: dict[str, list[tuple[str, Edge]]] = defaultdict(list)
    for edge in graph.edges:
        result[edge.source].append((edge.target, edge))
        if not edge.directed and not graph.directed:
            result[edge.target].append((edge.source, edge))
    return result


def path_cost(graph: Graph, path: list[str]) -> float:
    if len(path) < 2:
        return 0
    adj = adjacency(graph)
    total = 0.0
    for source, target in zip(path, path[1:]):
        edge = next((candidate for neighbor, candidate in adj[source] if neighbor == target), None)
        if edge is None:
            return math.inf
        total += edge.weight
    return total


def euclidean_heuristic(graph: Graph, goal: str) -> Callable[[str], float]:
    by_id = {node.id: node for node in graph.nodes}
    goal_node = by_id[goal]

    def estimate(node_id: str) -> float:
        node = by_id[node_id]
        return math.hypot(node.x - goal_node.x, node.y - goal_node.y)

    return estimate


def make_metrics(
    started_at: float,
    steps: list[AlgorithmStep],
    nodes_expanded: int,
    edges_checked: int,
    max_frontier_size: int,
    final_path: list[str],
    graph: Graph,
) -> AlgorithmMetrics:
    return AlgorithmMetrics(
        nodes_expanded=nodes_expanded,
        edges_checked=edges_checked,
        path_length=max(0, len(final_path) - 1),
        path_cost=path_cost(graph, final_path) if final_path else 0,
        steps=len(steps),
        runtime_ms=round((time.perf_counter() - started_at) * 1000, 3),
        max_frontier_size=max_frontier_size,
        found=bool(final_path),
    )


def validate_nodes(graph: Graph, start: str, goal: str) -> None:
    node_ids = {node.id for node in graph.nodes}
    missing = [node_id for node_id in [start, goal] if node_id not in node_ids]
    if missing:
        raise ValueError(f"Unknown node id(s): {', '.join(missing)}")


def ordered_ids(items: Iterable[str]) -> list[str]:
    return sorted(set(items))
