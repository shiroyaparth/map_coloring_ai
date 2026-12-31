"""Pydantic schemas for move validation endpoint."""

from typing import Dict, List
from pydantic import BaseModel, Field


class ValidateRequest(BaseModel):
    """Request payload for validating a color move."""

    region_id: int = Field(..., ge=0, description="Target region ID to color.")
    color: int = Field(..., ge=0, le=3, description="Color index (0: Red, 1: Green, 2: Blue, 3: Yellow).")
    neighbors: Dict[int, List[int]] = Field(
        ..., description="Adjacency graph mapping region ID to list of neighbor IDs."
    )
    current_colors: Dict[int, int] = Field(
        default_factory=dict,
        description="Current region color assignments {region_id: color_id}.",
    )


class ValidateResponse(BaseModel):
    """Response payload for move validation."""

    is_valid: bool = Field(
        description="True if assigning color to region respects neighbor constraints, False otherwise."
    )
