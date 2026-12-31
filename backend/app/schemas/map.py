"""Pydantic schemas for map generation."""

from typing import Dict, List, Tuple
from pydantic import BaseModel, Field


class MapGenerateRequest(BaseModel):
    """Request payload for map generation."""

    num_points: int = Field(
        default=50,
        ge=5,
        le=200,
        description="Number of seed points for Voronoi map generation.",
        examples=[50],
    )


class MapDataResponse(BaseModel):
    """Response payload containing generated Voronoi map data."""

    region_count: int = Field(description="Total number of valid bounded regions.")
    regions: List[List[Tuple[float, float]]] = Field(
        description="List of region polygons, each defined by vertex (x, y) coordinates."
    )
    neighbors: Dict[int, List[int]] = Field(
        description="Adjacency map mapping region ID to list of neighbor region IDs."
    )
    difficulty: Dict[int, int] = Field(
        description="Difficulty map mapping region ID to neighbor count (degree)."
    )
    region_ids: List[int] = Field(description="List of all region IDs [0, 1, ..., n-1].")
