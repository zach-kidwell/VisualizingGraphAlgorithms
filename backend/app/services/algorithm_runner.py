from __future__ import annotations

from app.algorithms import astar, bfs, dfs, greedy_best_first, grover, ucs
from app.models.graph import Graph, GraphGenerationConfig
from app.models.run import AlgorithmRun

RUNNERS = {
    "bfs": bfs.run,
    "dfs": dfs.run,
    "ucs": ucs.run,
    "dijkstra": ucs.run,
    "greedy": greedy_best_first.run,
    "astar": astar.run,
    "grover": grover.run,
}


def run_algorithm(
    algorithm: str,
    graph: Graph,
    start_node: str,
    goal_node: str,
    graph_config: GraphGenerationConfig | None = None,
) -> AlgorithmRun:
    normalized = algorithm.lower()
    if normalized not in RUNNERS:
        raise ValueError(f"Unsupported algorithm: {algorithm}")
    result = RUNNERS[normalized](graph, start_node, goal_node)
    display_name = "ucs" if normalized == "dijkstra" else normalized
    return AlgorithmRun(
        algorithm=display_name,
        graph=graph,
        graph_config=graph_config,
        start_node=start_node,
        goal_node=goal_node,
        steps=result.steps,
        metrics=result.metrics,
    )
