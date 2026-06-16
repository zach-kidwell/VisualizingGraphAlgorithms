from __future__ import annotations

import math
import time

from app.algorithms.common import SearchResult, make_metrics, validate_nodes
from app.models.graph import Graph
from app.models.run import AlgorithmStep


def run(graph: Graph, start: str, goal: str) -> SearchResult:
    validate_nodes(graph, start, goal)
    started_at = time.perf_counter()
    node_ids = [node.id for node in graph.nodes]
    iterations = max(1, round((math.pi / 4) * math.sqrt(len(node_ids))))
    steps: list[AlgorithmStep] = [
        AlgorithmStep(
            step=0,
            current_node=start,
            frontier=node_ids,
            explored=[],
            current_path=[start] if start in node_ids else [],
            current_cost=0,
            notes=(
                "Grover's algorithm starts in an equal superposition over every graph node. "
                "In this visualization, the graph's nodes are the unstructured search space."
            ),
        ),
        AlgorithmStep(
            step=1,
            current_node=goal,
            frontier=node_ids,
            explored=[],
            current_path=[goal],
            current_cost=0,
            notes=(
                f"The oracle marks {goal} as the target state. Grover search finds a marked item, "
                "not a shortest path through edges."
            ),
        ),
    ]

    for iteration in range(1, iterations + 1):
        sampled_frontier = _rotating_window(node_ids, iteration - 1, max(1, min(len(node_ids), math.ceil(math.sqrt(len(node_ids))))))
        steps.append(
            AlgorithmStep(
                step=len(steps),
                current_node=goal if iteration == iterations else sampled_frontier[0],
                frontier=sampled_frontier,
                explored=node_ids if iteration == iterations else [],
                current_path=[goal] if iteration == iterations else sampled_frontier,
                final_path=[goal] if iteration == iterations else [],
                current_cost=iteration,
                notes=(
                    f"Grover iteration {iteration} applies the oracle phase flip and diffusion operator, "
                    "amplifying the marked node's measurement probability."
                ),
            )
        )

    steps.append(
        AlgorithmStep(
            step=len(steps),
            current_node=goal,
            frontier=[],
            explored=node_ids,
            current_path=[goal],
            final_path=[goal],
            current_cost=iterations,
            notes=f"Measurement returns the marked node {goal} after about O(sqrt(N)) oracle queries.",
        )
    )
    metrics = make_metrics(
        started_at=started_at,
        steps=steps,
        nodes_expanded=iterations,
        edges_checked=0,
        max_frontier_size=len(node_ids),
        final_path=[goal],
        graph=graph,
    )
    metrics.path_length = 0
    metrics.path_cost = 0
    return SearchResult(steps, metrics)


def _rotating_window(items: list[str], start: int, size: int) -> list[str]:
    if not items:
        return []
    return [items[(start + offset) % len(items)] for offset in range(size)]
