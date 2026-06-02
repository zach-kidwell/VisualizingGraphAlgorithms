from fastapi import APIRouter, HTTPException, Response

from app.models.run import AlgorithmRun, SavedRunSummary
from app.repositories.run_repository import delete_run, get_run, list_runs

router = APIRouter(prefix="/api/runs", tags=["runs"])


@router.get("", response_model=list[SavedRunSummary])
def index() -> list[SavedRunSummary]:
    return list_runs()


@router.get("/{run_id}", response_model=AlgorithmRun)
def show(run_id: int) -> AlgorithmRun:
    run = get_run(run_id)
    if run is None:
        raise HTTPException(status_code=404, detail="Run not found")
    return run


@router.delete("/{run_id}", status_code=204)
def destroy(run_id: int) -> Response:
    if not delete_run(run_id):
        raise HTTPException(status_code=404, detail="Run not found")
    return Response(status_code=204)
