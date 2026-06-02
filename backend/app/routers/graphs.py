from fastapi import APIRouter

from app.models.graph import Graph, GraphGenerationConfig
from app.services.graph_generator import generate_graph

router = APIRouter(prefix="/api/graphs", tags=["graphs"])


@router.post("/generate", response_model=Graph)
def generate(config: GraphGenerationConfig) -> Graph:
    return generate_graph(config)
