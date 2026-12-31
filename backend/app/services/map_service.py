"""Map service encapsulating Voronoi generation and repository persistence."""

import sys
import os
from typing import Optional
from sqlalchemy.orm import Session

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from map.generator import generate_voronoi_map
from backend.app.schemas.map import MapDataResponse
from backend.app.utils.helpers import convert_set_neighbors_to_dict_list
from backend.app.repositories.map_repository import MapRepository
from backend.app.repositories.statistics_repository import StatisticsRepository


class MapService:
    """Service class for generating, persisting, and formatting Voronoi maps."""

    @staticmethod
    def generate_map(num_points: int = 50, db: Optional[Session] = None) -> MapDataResponse:
        """Generate a random Voronoi map and persist it if database session is provided.

        Args:
            num_points: Number of seed points.
            db: Optional database session.

        Returns:
            MapDataResponse containing region polygons, adjacency graph, and metadata.
        """
        regions, map_graph = generate_voronoi_map(num_points)

        formatted_regions = [
            [(float(x), float(y)) for x, y in poly]
            for poly in regions
        ]

        neighbors_list_dict = convert_set_neighbors_to_dict_list(map_graph.neighbors)
        region_ids = list(range(map_graph.region_count))

        difficulty_str = "Easy" if num_points <= 20 else ("Medium" if num_points <= 50 else "Hard")

        if db is not None:
            try:
                map_repo = MapRepository(db)
                stats_repo = StatisticsRepository(db)

                map_data_dict = {
                    "regions": formatted_regions,
                    "neighbors": neighbors_list_dict,
                    "difficulty": map_graph.difficulty,
                }
                map_repo.create_map(
                    seed_points=num_points,
                    difficulty=difficulty_str,
                    region_count=map_graph.region_count,
                    map_data=map_data_dict,
                )
                stats_repo.increment_maps_generated()
            except Exception as e:
                pass  # Graceful fallback if database persistence fails

        return MapDataResponse(
            region_count=map_graph.region_count,
            regions=formatted_regions,
            neighbors=neighbors_list_dict,
            difficulty=map_graph.difficulty,
            region_ids=region_ids,
        )
