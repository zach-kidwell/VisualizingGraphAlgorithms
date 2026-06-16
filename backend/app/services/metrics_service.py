from __future__ import annotations

from app.algorithms.common import path_cost
from app.models.graph import Graph
from app.models.run import AlgorithmRun


def mark_optimal_runs(graph: Graph, runs: list[AlgorithmRun]) -> dict[str, bool | None]:
    pathfinding_runs = [run for run in runs if run.algorithm != "grover"]
    found_costs = [run.metrics.path_cost for run in pathfinding_runs if run.metrics.found]
    if not found_costs:
        return {run.algorithm: None for run in runs}
    best_cost = min(found_costs)
    return {
        run.algorithm: None
        if run.algorithm == "grover"
        else (
            abs(path_cost(graph, run.steps[-1].final_path if run.steps else []) - best_cost) < 1e-9
            if run.metrics.found
            else False
        )
        for run in runs
    }


COMPLEXITIES = [
    {
        "algorithm": "Breadth-First Search",
        "complete": "Yes",
        "optimal": "Yes for unweighted graphs",
        "time_complexity": "O(V + E)",
        "space_complexity": "O(V)",
        "weighted_edges": "No",
        "uses_heuristic": "No",
        "best_use_case": "Shortest paths by edge count in unweighted graphs.",
    },
    {
        "algorithm": "Depth-First Search",
        "complete": "Yes for finite graphs",
        "optimal": "No",
        "time_complexity": "O(V + E)",
        "space_complexity": "O(V)",
        "weighted_edges": "No",
        "uses_heuristic": "No",
        "best_use_case": "Reachability, traversal, cycle-style exploration.",
    },
    {
        "algorithm": "Uniform Cost Search / Dijkstra",
        "complete": "Yes with nonnegative weights",
        "optimal": "Yes",
        "time_complexity": "O((V + E) log V)",
        "space_complexity": "O(V)",
        "weighted_edges": "Yes",
        "uses_heuristic": "No",
        "best_use_case": "Lowest-cost paths when edge weights matter.",
    },
    {
        "algorithm": "Greedy Best-First Search",
        "complete": "Not guaranteed",
        "optimal": "No",
        "time_complexity": "O((V + E) log V)",
        "space_complexity": "O(V)",
        "weighted_edges": "Can traverse, not optimize",
        "uses_heuristic": "Yes",
        "best_use_case": "Fast goal-directed exploration with acceptable risk.",
    },
    {
        "algorithm": "A* Search",
        "complete": "Yes with suitable assumptions",
        "optimal": "Yes with admissible/consistent heuristic",
        "time_complexity": "O((V + E) log V)",
        "space_complexity": "O(V)",
        "weighted_edges": "Yes",
        "uses_heuristic": "Yes",
        "best_use_case": "Pathfinding when a reliable heuristic is available.",
    },
    {
        "algorithm": "Shor's Algorithm",
        "complete": "Yes for integer factorization on an ideal fault-tolerant quantum computer",
        "optimal": "Not a shortest-path algorithm",
        "time_complexity": "Polynomial in log N; commonly O((log N)^3) for quantum order finding",
        "space_complexity": "Polynomial in log N",
        "weighted_edges": "N/A",
        "uses_heuristic": "No",
        "best_use_case": "Factoring integers by reducing factoring to period finding.",
    },
    {
        "algorithm": "Grover's Algorithm",
        "complete": "Yes for finding a marked item with a valid oracle",
        "optimal": "Optimal query complexity for unstructured search",
        "time_complexity": "O(sqrt(N)) oracle queries",
        "space_complexity": "O(log N) qubits plus oracle workspace",
        "weighted_edges": "N/A",
        "uses_heuristic": "No",
        "best_use_case": "Finding a marked item in an unstructured search space.",
    },
]
