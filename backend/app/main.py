import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.repositories.run_repository import init_db
from app.routers import algorithms, graphs, runs

app = FastAPI(
    title="Visualizing Graph Algorithms API",
    description="Generate graphs, execute search algorithms, and return step-by-step visualization traces.",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        *[origin.strip() for origin in os.getenv("ALLOWED_ORIGINS", "").split(",") if origin.strip()],
    ],
    allow_origin_regex=r"https://.*\.onrender\.com",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(graphs.router)
app.include_router(algorithms.router)
app.include_router(runs.router)


@app.on_event("startup")
def startup() -> None:
    init_db()


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
