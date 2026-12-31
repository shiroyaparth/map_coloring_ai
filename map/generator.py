"""Voronoi map generator module."""

import random
from typing import Dict, List, Tuple

import numpy as np
from scipy.spatial import Voronoi

from config import MAP_MARGIN_X, MAP_MARGIN_Y
from map.geometry import Polygon
from map.graph import MapGraph


def generate_voronoi_map(num_points: int) -> Tuple[List[Polygon], MapGraph]:
    """Generate a random planar map using Voronoi tessellation.

    Args:
        num_points: Number of seed points to scatter. Controls map density.

    Returns:
        Tuple of (regions, map_graph) where:
            regions: List of polygons representing bounded Voronoi cells.
            map_graph: MapGraph object describing region adjacency topology.
    """
    seed_points = np.array([
        (random.randint(*MAP_MARGIN_X), random.randint(*MAP_MARGIN_Y))
        for _ in range(num_points)
    ])

    voronoi = Voronoi(seed_points)

    regions: List[Polygon] = []
    point_to_region_id: Dict[int, int] = {}

    for point_index, region_index in enumerate(voronoi.point_region):
        region_vertex_ids = voronoi.regions[region_index]

        # Ignore infinite/unbounded cells (indicated by -1 or empty vertex list)
        if -1 in region_vertex_ids or len(region_vertex_ids) == 0:
            continue

        polygon = [tuple(voronoi.vertices[v]) for v in region_vertex_ids]
        point_to_region_id[point_index] = len(regions)
        regions.append(polygon)

    region_count = len(regions)
    neighbors: Dict[int, set] = {i: set() for i in range(region_count)}

    for p1, p2 in voronoi.ridge_points:
        if p1 in point_to_region_id and p2 in point_to_region_id:
            r1 = point_to_region_id[p1]
            r2 = point_to_region_id[p2]

            neighbors[r1].add(r2)
            neighbors[r2].add(r1)

    map_graph = MapGraph(region_count, neighbors)
    return regions, map_graph
