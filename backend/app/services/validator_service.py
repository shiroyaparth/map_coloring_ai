"""Validation service encapsulating constraint checking for REST APIs."""

import sys
import os
from typing import Dict, List, Set

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from ai.validator import is_valid_color, is_map_solved
from backend.app.utils.helpers import convert_dict_list_to_set_neighbors


class ValidatorService:
    """Service class for validating region color choices and map completion."""

    @staticmethod
    def validate_move(
        region_id: int,
        color: int,
        neighbors: Dict[int, List[int]],
        current_colors: Dict[int, int],
    ) -> bool:
        """Validate if assigning color to region_id respects map coloring constraints.

        Args:
            region_id: Target region ID.
            color: Color index (0..3).
            neighbors: Adjacency dictionary.
            current_colors: Current color assignments.

        Returns:
            True if move is legal, False otherwise.
        """
        neighbors_set = convert_dict_list_to_set_neighbors(neighbors)
        return is_valid_color(region_id, color, current_colors, neighbors_set)

    @staticmethod
    def check_solved(
        region_count: int,
        neighbors: Dict[int, List[int]],
        current_colors: Dict[int, int],
    ) -> bool:
        """Check if all regions are assigned valid colors.

        Args:
            region_count: Total region count.
            neighbors: Adjacency dictionary.
            current_colors: Current color assignments.

        Returns:
            True if map is solved.
        """
        neighbors_set = convert_dict_list_to_set_neighbors(neighbors)
        return is_map_solved(current_colors, neighbors_set, region_count)
