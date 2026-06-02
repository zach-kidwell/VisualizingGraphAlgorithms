from __future__ import annotations

import time
from collections import deque

from app.algorithms.common import SearchResult, adjacency, make_metrics, ordered_ids, validate_nodes
from app.models.graph import Graph
from app.models.run import AlgorithmStep


def run(graph: Graph, start: str, goal: str) -> SearchResult:
    validate_nodes(graph, start, goal)
    started_at = time.perf_counter()
    adj = adjacency(graph)
    queue = deque([(start, [start])])
    explored: set[str] = set()
    seen: set[str] = {start}
    steps: list[AlgorithmStep] = []
    nodes_expanded = edges_checked = 0
    max_frontier = 1

    while queue:
        current, path = queue.popleft()
        explored.add(current)
        nodes_expanded += 1
        considered: list[str] = []
        if current == goal:
            steps.append(AlgorithmStep(step=len(steps), current_node=current, frontier=[n for n, _ in queue], explored=ordered_ids(explored), current_path=path, final_path=path, current_cost=len(path) - 1, notes=f"BFS reached {goal} with the shallowest unweighted path."))
            return SearchResult(steps, make_metrics(started_at, steps, nodes_expanded, edges_checked, max_frontier, path, graph))

        for neighbor, edge in adj[current]:
            edges_checked += 1
            considered.append(edge.id)
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append((neighbor, path + [neighbor]))
        max_frontier = max(max_frontier, len(queue))
        steps.append(AlgorithmStep(step=len(steps), current_node=current, frontier=[n for n, _ in queue], explored=ordered_ids(explored), considered_edges=considered, current_path=path, current_cost=len(path) - 1, notes=f"BFS expanded {current} and enqueued unseen neighbors."))

    steps.append(AlgorithmStep(step=len(steps), frontier=[], explored=ordered_ids(explored), notes="BFS exhausted the frontier without finding a path."))
    return SearchResult(steps, make_metrics(started_at, steps, nodes_expanded, edges_checked, max_frontier, [], graph))
