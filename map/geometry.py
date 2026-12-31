"""Geometry utilities for 2D polygon calculations and spatial queries."""

from typing import List, Tuple
import numpy as np

Point = Tuple[float, float]
Polygon = List[Point]


def point_in_polygon(point: Point, polygon: Polygon) -> bool:
    """Ray-casting algorithm to test whether a point lies inside a 2D polygon.

    Includes a fast bounding-box pre-check to accelerate collision queries.

    Args:
        point: (x, y) coordinates of the test point.
        polygon: List of (x, y) vertices defining a simple polygon.

    Returns:
        True if the point lies strictly inside the polygon, False otherwise.
    """
    x, y = point

    # Bounding box pre-check optimization
    min_x = min(pt[0] for pt in polygon)
    max_x = max(pt[0] for pt in polygon)
    min_y = min(pt[1] for pt in polygon)
    max_y = max(pt[1] for pt in polygon)

    if not (min_x <= x <= max_x and min_y <= y <= max_y):
        return False

    inside = False
    num_vertices = len(polygon)

    for i in range(num_vertices):
        x1, y1 = polygon[i]
        x2, y2 = polygon[(i + 1) % num_vertices]

        if ((y1 > y) != (y2 > y)) and (x < (x2 - x1) * (y - y1) / (y2 - y1) + x1):
            inside = not inside

    return inside


def polygon_centroid(polygon: Polygon) -> Point:
    """Calculate the arithmetic mean centroid of a polygon's vertices.

    Args:
        polygon: List of (x, y) vertex coordinates.

    Returns:
        (x, y) centroid tuple.
    """
    mean_coords = np.mean(polygon, axis=0)
    return float(mean_coords[0]), float(mean_coords[1])
