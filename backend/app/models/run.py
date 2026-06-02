from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, Field

from app.models.graph import Graph, GraphGenerationConfig


class AlgorithmStep(BaseModel):
    step: int
    current_node: str | None = None
    frontier: list[str] = Field(default_factory=list)
    explored: list[str] = Field(default_factory=list)
    considered_edges: list[str] = Field(default_factory=list)
    current_path: list[str] = Field(default_factory=list)
    final_path: list[str] = Field(default_factory=list)
    current_cost: float = 0
    notes: str


class AlgorithmMetrics(BaseModel):
    nodes_expanded: int = 0
    edges_checked: int = 0
    path_length: int = 0
    path_cost: float = 0
    steps: int = 0
    runtime_ms: float = 0
    max_frontier_size: int = 0
    found: bool = False


class AlgorithmRun(BaseModel):
    id: int | None = None
    algorithm: str
    graph: Graph
    graph_config: GraphGenerationConfig | None = None
    start_node: str
    goal_node: str
    steps: list[AlgorithmStep]
    metrics: AlgorithmMetrics
    created_at: datetime | None = None


class SavedRunSummary(BaseModel):
    id: int
    algorithm: str
    start_node: str
    goal_node: str
    metrics: AlgorithmMetrics
    created_at: datetime
