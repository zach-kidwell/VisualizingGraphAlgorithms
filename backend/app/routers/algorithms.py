from fastapi import APIRouter, HTTPException

from app.algorithms.shor import simulate_shor
from app.repositories.run_repository import save_run
from app.schemas.algorithm_schema import AlgorithmRunRequest, AlgorithmRunResponse, CompareRequest, CompareResult, ComplexityInfo, ShorRunRequest, ShorRunResponse
from app.services.algorithm_runner import run_algorithm
from app.services.metrics_service import COMPLEXITIES, mark_optimal_runs

router = APIRouter(prefix="/api/algorithms", tags=["algorithms"])


@router.post("/run", response_model=AlgorithmRunResponse)
def run(request: AlgorithmRunRequest) -> AlgorithmRunResponse:
    try:
        algorithm_run = run_algorithm(
            request.algorithm,
            request.graph,
            request.start_node,
            request.goal_node,
            request.graph_config,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    if request.save:
        algorithm_run = save_run(algorithm_run)
    return AlgorithmRunResponse(run=algorithm_run)


@router.post("/compare", response_model=list[CompareResult])
def compare(request: CompareRequest) -> list[CompareResult]:
    try:
        runs = [
            run_algorithm(algorithm, request.graph, request.start_node, request.goal_node, request.graph_config)
            for algorithm in request.algorithms
        ]
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
    optimal = mark_optimal_runs(request.graph, runs)
    if request.save:
        runs = [save_run(run) for run in runs]
    return [
        CompareResult(
            algorithm=run.algorithm,
            final_path=run.steps[-1].final_path if run.steps else [],
            metrics=run.metrics,
            steps=run.steps,
            optimal=optimal.get(run.algorithm),
        )
        for run in runs
    ]


@router.get("/complexities", response_model=list[ComplexityInfo])
def complexities() -> list[ComplexityInfo]:
    return [ComplexityInfo(**entry) for entry in COMPLEXITIES]


@router.post("/shor", response_model=ShorRunResponse)
def shor(request: ShorRunRequest) -> ShorRunResponse:
    try:
        return ShorRunResponse(run=simulate_shor(request.n, request.base, request.seed))
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
