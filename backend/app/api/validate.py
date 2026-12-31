"""Validation API endpoint router."""

from fastapi import APIRouter, status
from backend.app.schemas.validate import ValidateRequest, ValidateResponse
from backend.app.services.validator_service import ValidatorService

router = APIRouter(tags=["Validation"])


@router.post(
    "/validate",
    response_model=ValidateResponse,
    status_code=status.HTTP_200_OK,
    summary="Validate Color Move",
    description="Validates whether assigning a specific color to a region satisfies map coloring constraints.",
)
def validate_move(request: ValidateRequest):
    """Validate if a proposed color choice for a region is legal."""
    is_valid = ValidatorService.validate_move(
        region_id=request.region_id,
        color=request.color,
        neighbors=request.neighbors,
        current_colors=request.current_colors,
    )
    return ValidateResponse(is_valid=is_valid)
