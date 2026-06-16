from app.algorithms import astar, bfs, dfs, greedy_best_first, grover, ucs
from app.algorithms.shor import simulate_shor
from app.models.graph import Edge, Graph, Node


def sample_weighted_graph() -> Graph:
    return Graph(
        weighted=True,
        nodes=[
            Node(id="A", x=0, y=0),
            Node(id="B", x=1, y=0),
            Node(id="C", x=2, y=0),
            Node(id="D", x=3, y=0),
        ],
        edges=[
            Edge(id="AB", source="A", target="B", weight=1),
            Edge(id="BD", source="B", target="D", weight=7),
            Edge(id="AC", source="A", target="C", weight=2),
            Edge(id="CD", source="C", target="D", weight=2),
        ],
    )


def final_path(result):
    return result.steps[-1].final_path


def test_bfs_finds_shallowest_path_by_edges():
    result = bfs.run(sample_weighted_graph(), "A", "D")
    assert result.metrics.found is True
    assert len(final_path(result)) == 3


def test_ucs_finds_lowest_cost_path():
    result = ucs.run(sample_weighted_graph(), "A", "D")
    assert final_path(result) == ["A", "C", "D"]
    assert result.metrics.path_cost == 4


def test_astar_matches_lowest_cost_with_distance_heuristic():
    result = astar.run(sample_weighted_graph(), "A", "D")
    assert final_path(result) == ["A", "C", "D"]
    assert result.metrics.path_cost == 4


def test_dfs_and_greedy_return_step_traces():
    graph = sample_weighted_graph()
    assert dfs.run(graph, "A", "D").steps
    assert greedy_best_first.run(graph, "A", "D").steps


def test_shor_simulation_factors_15():
    result = simulate_shor(15, base=2)
    assert result.metrics.success is True
    assert sorted(result.metrics.factors) == [3, 5]
    assert result.metrics.period == 4


def test_grover_marks_goal_node_in_graph_space():
    result = grover.run(sample_weighted_graph(), "A", "D")
    assert result.metrics.found is True
    assert result.steps[-1].final_path == ["D"]
    assert result.metrics.edges_checked == 0
