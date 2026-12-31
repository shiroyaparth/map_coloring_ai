"""MapRepository implementation."""

from sqlalchemy.orm import Session
from backend.app.models.map import MapModel
from backend.app.repositories.base import BaseRepository


class MapRepository(BaseRepository[MapModel]):
    """Data access repository for Maps."""

    def __init__(self, db: Session) -> None:
        super().__init__(MapModel, db)

    def create_map(self, seed_points: int, difficulty: str, region_count: int, map_data: dict) -> MapModel:
        """Create and persist a new generated map."""
        new_map = MapModel(
            seed_points=seed_points,
            difficulty=difficulty,
            region_count=region_count,
            map_data=map_data,
        )
        return self.create(new_map)
