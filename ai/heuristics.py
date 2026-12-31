"""Search heuristics module for CSP variable selection."""

from typing import Dict, Optional, Set
from config import MRV_SENTINEL, NUM_COLORS
from ai.validator import is_valid_color


def select_mrv_region(
    region_count: int,
    neighbors: Dict[int, Set[int]],
    region_color: Dict[int, int],
) -> Optional[int]:
    """Select the uncolored region with the Minimum Remaining Values (MRV).

    The MRV heuristic prioritizes the most constrained variable (the region
    with the fewest remaining legal color choices), allowing early failure detection
    and significantly pruning the backtracking search space.

    Args:
        region_count: Total region count.
        neighbors: Adjacency dictionary.
        region_color: Current coloring assignment map.

    Returns:
        Region ID with the smallest number of valid colors, or None if all are colored.
    """
    best_region: Optional[int] = None
    best_option_count: int = MRV_SENTINEL

    for region in range(region_count):
        if region in region_color:
            continue

        options_count = 0
        for color in range(NUM_COLORS):
            if is_valid_color(region, color, region_color, neighbors):
                options_count += 1

        if options_count < best_option_count:
            best_option_count = options_count
            best_region = region

    return best_region
