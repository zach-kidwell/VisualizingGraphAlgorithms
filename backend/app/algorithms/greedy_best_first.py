from __future__ import annotations

import time
from heapq import heappop, heappush

from app.algorithms.common import PriorityItem, SearchResult, adjacency, euclidean_heuristic, make_metrics, ordered_ids, validate_nodes
from app.models.graph import Graph
from app.models.run import AlgorithmStep


def run(graph: Graph, start: str, goal: str) -> SearchResult:
    validate_nodes(graph, start, goal)
    started_at = time.perf_counter()
    adj = adjacency(graph)
    heuristic = euclidean_heuristic(graph, goal)
    heap: list[PriorityItem] = [PriorityItem(heuristic(start), 0, start, [start], 0)]
    seen: set[str] = {start}
    explored: set[str] = set()
    steps: list[AlgorithmStep] = []
    nodes_expanded = edges_checked = order = 0
    max_frontier = 1

    while heap:
        item = heappop(heap)
        explored.add(item.node)
        nodes_expanded += 1
        considered: list[str] = []
        if item.node == goal:
            steps.append(AlgorithmStep(step=len(steps), current_node=item.node, frontier=[entry.node for entry in heap], explored=ordered_ids(explored), current_path=item.path, final_path=item.path, current_cost=item.cost, notes=f"Greedy Best-First reached {goal}; it follows the heuristic and may miss cheaper paths."))
            return SearchResult(steps, make_metrics(started_at, steps, nodes_expanded, edges_checked, max_frontier, item.path, graph))

        for neighbor, edge in adj[item.node]:
            edges_checked += 1
            considered.append(edge.id)
            if neighbor not in seen:
                seen.add(neighbor)
                order += 1
                heappush(heap, PriorityItem(heuristic(neighbor), order, neighbor, item.path + [neighbor], item.cost + edge.weight))
        max_frontier = max(max_frontier, len(heap))
        steps.append(AlgorithmStep(step=len(steps), current_node=item.node, frontier=[entry.node for entry in heap], explored=ordered_ids(explored), considered_edges=considered, current_path=item.path, current_cost=item.cost, notes=f"Greedy Best-First expanded {item.node} using straight-line distance to the goal."))

    steps.append(AlgorithmStep(step=len(steps), frontier=[], explored=ordered_ids(explored), notes="Greedy Best-First exhausted the priority queue without finding a path."))
    return SearchResult(steps, make_metrics(started_at, steps, nodes_expanded, edges_checked, max_frontier, [], graph))
