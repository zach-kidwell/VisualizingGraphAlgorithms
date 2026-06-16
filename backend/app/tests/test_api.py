from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_generate_and_run_bfs():
    config = {"node_count": 8, "edge_density": 0.2, "seed": 42}
    graph = client.post("/api/graphs/generate", json=config).json()
    response = client.post(
        "/api/algorithms/run",
        json={
            "algorithm": "bfs",
            "graph": graph,
            "start_node": graph["nodes"][0]["id"],
            "goal_node": graph["nodes"][-1]["id"],
            "graph_config": config,
            "save": False,
        },
    )
    assert response.status_code == 200
    payload = response.json()["run"]
    assert payload["steps"]
    assert "nodes_expanded" in payload["metrics"]


def test_complexities_endpoint_contains_all_algorithms():
    response = client.get("/api/algorithms/complexities")
    assert response.status_code == 200
    assert len(response.json()) == 7


def test_shor_endpoint_returns_steps():
    response = client.post("/api/algorithms/shor", json={"n": 21, "base": 2})
    assert response.status_code == 200
    payload = response.json()["run"]
    assert payload["metrics"]["success"] is True
    assert payload["steps"]
