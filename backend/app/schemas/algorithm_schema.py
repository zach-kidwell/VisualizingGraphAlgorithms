from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field

from app.algorithms.shor import ShorRun
from app.models.graph import Graph, GraphGenerationConfig
from app.models.run import AlgorithmMetrics, AlgorithmRun, AlgorithmStep

AlgorithmName = Literal["bfs", "dfs", "ucs", "dijkstra", "greedy", "astar", "grover"]


class AlgorithmRunRequest(BaseModel):
    algorithm: AlgorithmName
    graph: Graph
    start_node: str
    goal_node: str
    graph_config: GraphGenerationConfig | None = None
    save: bool = True


class AlgorithmRunResponse(BaseModel):
    run: AlgorithmRun


class CompareRequest(BaseModel):
    algorithms: list[AlgorithmName] = ["bfs", "dfs", "ucs", "greedy", "astar"]
    graph: Graph
    start_node: str
    goal_node: str
    graph_config: GraphGenerationConfig | None = None
    save: bool = False


class CompareResult(BaseModel):
    algorithm: str
    final_path: list[str]
    metrics: AlgorithmMetrics
    steps: list[AlgorithmStep]
    optimal: bool | None = None


class ComplexityInfo(BaseModel):
    algorithm: str
    complete: str
    optimal: str
    time_complexity: str
    space_complexity: str
    weighted_edges: str
    uses_heuristic: str
    best_use_case: str


class ShorRunRequest(BaseModel):
    n: int = Field(default=15, ge=3, le=99991)
    base: int | None = Field(default=None, ge=2)
    seed: int | None = None


class ShorRunResponse(BaseModel):
    run: ShorRun
