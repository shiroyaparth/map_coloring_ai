"""AI solver and hint API endpoint router."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.schemas.solver import (
    SolveRequest,
    SolveResponse,
    HintRequest,
    HintResponse,
)
from backend.app.services.solver_service import SolverService

router = APIRouter(tags=["AI Solver"])


@router.post(
    "/solve",
    response_model=SolveResponse,
    status_code=status.HTTP_200_OK,
    summary="Solve Map",
    description="Executes the MRV + Backtracking search algorithm to solve the map coloring problem.",
)
def solve_map(
    request: SolveRequest,
    db: Session = Depends(get_db),
):
    """Run the AI solver to compute a complete valid 4-coloring assignment."""
    return SolverService.solve(
        region_count=request.num_regions,
        neighbors=request.neighbors,
        initial_colors=request.current_colors,
        db=db,
    )


@router.post(
    "/hint",
    response_model=HintResponse,
    status_code=status.HTTP_200_OK,
    summary="Get Next Best Move Hint",
    description="Uses the MRV heuristic to select the most constrained region and returns valid color options.",
)
def get_hint(request: HintRequest):
    """Get the next recommended move hint based on Minimum Remaining Values heuristic."""
    return SolverService.get_hint(
        region_count=request.num_regions,
        neighbors=request.neighbors,
        current_colors=request.current_colors,
    )
