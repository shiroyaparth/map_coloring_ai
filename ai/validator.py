"""Constraint checking module for map coloring validation."""

from typing import Dict, Set


def is_valid_color(
    region: int,
    color: int,
    region_color: Dict[int, int],
    neighbors: Dict[int, Set[int]],
) -> bool:
    """Check if assigning a color to a region respects the map coloring constraint.

    Constraint: No two adjacent regions can share the same color.

    Args:
        region: Target region ID.
        color: Proposed color index (0 to NUM_COLORS - 1).
        region_color: Current coloring assignment map {region_id: color_index}.
        neighbors: Adjacency map {region_id: set_of_neighbor_ids}.

    Returns:
        True if valid (no neighbor shares the color), False otherwise.
    """
    for neighbor in neighbors.get(region, set()):
        if region_color.get(neighbor) == color:
            return False
    return True


def is_map_solved(
    region_color: Dict[int, int],
    neighbors: Dict[int, Set[int]],
    region_count: int,
) -> bool:
    """Verify whether the map is completely and validly colored.

    Args:
        region_color: Current coloring assignment map {region_id: color_index}.
        neighbors: Adjacency map {region_id: set_of_neighbor_ids}.
        region_count: Total number of regions in the map.

    Returns:
        True if all regions are assigned and all neighbor constraints hold.
    """
    if len(region_color) != region_count:
        return False

    for region, neighbor_set in neighbors.items():
        region_c = region_color.get(region)
        for neighbor in neighbor_set:
            if region_c == region_color.get(neighbor):
                return False

    return True
