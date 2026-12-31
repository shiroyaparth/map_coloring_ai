"""Map generation API endpoint router."""

from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.schemas.map import MapGenerateRequest, MapDataResponse
from backend.app.services.map_service import MapService

router = APIRouter(tags=["Map Generation"])


@router.post(
    "/generate-map",
    response_model=MapDataResponse,
    status_code=status.HTTP_200_OK,
    summary="Generate Voronoi Map",
    description="Generates a random Voronoi map with bounded polygon regions and adjacency graph data.",
)
def generate_map(
    request: MapGenerateRequest = MapGenerateRequest(),
    db: Session = Depends(get_db),
):
    """Generate a Voronoi map based on the requested seed point count."""
    return MapService.generate_map(num_points=request.num_points, db=db)
