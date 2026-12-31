"""Pydantic schemas for AI solver and hint endpoints."""

from typing import Dict, List, Optional
from pydantic import BaseModel, Field


class SolveRequest(BaseModel):
    """Request payload for AI solver."""

    num_regions: int = Field(..., ge=1, description="Total number of map regions.")
    neighbors: Dict[int, List[int]] = Field(
        ..., description="Adjacency graph mapping region ID to list of neighbor IDs."
    )
    current_colors: Dict[int, int] = Field(
        default_factory=dict,
        description="Optional initial color assignments {region_id: color_id}.",
    )


class SolveResponse(BaseModel):
    """Response payload for AI solver execution."""

    solved: bool = Field(description="True if a valid 4-coloring solution was found.")
    solution: Dict[int, int] = Field(
        description="Final complete region color assignment {region_id: color_id}."
    )
    steps: int = Field(description="Total search steps taken by the MRV backtracking algorithm.")
    execution_time_seconds: float = Field(
        description="Execution duration of the solver in seconds."
    )


class HintRequest(BaseModel):
    """Request payload for requesting an MRV hint."""

    num_regions: int = Field(..., ge=1, description="Total number of map regions.")
    neighbors: Dict[int, List[int]] = Field(
        ..., description="Adjacency graph mapping region ID to list of neighbor IDs."
    )
    current_colors: Dict[int, int] = Field(
        default_factory=dict,
        description="Current region color assignments {region_id: color_id}.",
    )


class HintResponse(BaseModel):
    """Response payload containing recommended MRV next move."""

    recommended_region: Optional[int] = Field(
        description="Region ID recommended by MRV heuristic, or null if all colored."
    )
    valid_colors: List[int] = Field(
        description="List of legal color choices (0..3) for the recommended region."
    )
