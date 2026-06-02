from __future__ import annotations

from typing import Literal

from pydantic import BaseModel, Field


class Node(BaseModel):
    id: str
    label: str | None = None
    x: float
    y: float


class Edge(BaseModel):
    id: str
    source: str
    target: str
    weight: float = Field(default=1, ge=0)
    directed: bool = False


class Graph(BaseModel):
    nodes: list[Node]
    edges: list[Edge]
    directed: bool = False
    weighted: bool = False
    graph_type: Literal["random", "grid"] = "random"


class GraphGenerationConfig(BaseModel):
    graph_type: Literal["random", "grid"] = "random"
    node_count: int = Field(default=18, ge=2, le=80)
    edge_density: float = Field(default=0.18, ge=0.0, le=1.0)
    directed: bool = False
    weighted: bool = False
    min_weight: int = Field(default=1, ge=1, le=50)
    max_weight: int = Field(default=10, ge=1, le=100)
    seed: int | None = None
    grid_rows: int = Field(default=6, ge=2, le=20)
    grid_cols: int = Field(default=6, ge=2, le=20)
    wall_density: float = Field(default=0.12, ge=0.0, le=0.4)
