from __future__ import annotations

import time

from app.algorithms.common import SearchResult, adjacency, make_metrics, ordered_ids, validate_nodes
from app.models.graph import Graph
from app.models.run import AlgorithmStep


def run(graph: Graph, start: str, goal: str) -> SearchResult:
    validate_nodes(graph, start, goal)
    started_at = time.perf_counter()
    adj = adjacency(graph)
    stack = [(start, [start])]
    explored: set[str] = set()
    seen: set[str] = {start}
    steps: list[AlgorithmStep] = []
    nodes_expanded = edges_checked = 0
    max_frontier = 1

    while stack:
        current, path = stack.pop()
        explored.add(current)
        nodes_expanded += 1
        considered: list[str] = []
        if current == goal:
            steps.append(AlgorithmStep(step=len(steps), current_node=current, frontier=[n for n, _ in stack], explored=ordered_ids(explored), current_path=path, final_path=path, current_cost=len(path) - 1, notes=f"DFS reached {goal}; the first depth-first path is not guaranteed optimal."))
            return SearchResult(steps, make_metrics(started_at, steps, nodes_expanded, edges_checked, max_frontier, path, graph))

        for neighbor, edge in reversed(adj[current]):
            edges_checked += 1
            considered.append(edge.id)
            if neighbor not in seen:
                seen.add(neighbor)
                stack.append((neighbor, path + [neighbor]))
        max_frontier = max(max_frontier, len(stack))
        steps.append(AlgorithmStep(step=len(steps), current_node=current, frontier=[n for n, _ in stack], explored=ordered_ids(explored), considered_edges=considered, current_path=path, current_cost=len(path) - 1, notes=f"DFS expanded {current} and pushed the deepest available branch."))

    steps.append(AlgorithmStep(step=len(steps), frontier=[], explored=ordered_ids(explored), notes="DFS exhausted the stack without finding a path."))
    return SearchResult(steps, make_metrics(started_at, steps, nodes_expanded, edges_checked, max_frontier, [], graph))
