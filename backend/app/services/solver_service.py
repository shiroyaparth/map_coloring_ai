"""AI solver service running Pygame-decoupled MRV backtracking algorithms."""

import sys
import os
import time
from typing import Dict, List, Optional, Set
from sqlalchemy.orm import Session

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../../..")))

from config import NUM_COLORS
from ai.heuristics import select_mrv_region
from ai.validator import is_valid_color
from backend.app.schemas.solver import SolveResponse, HintResponse
from backend.app.utils.helpers import convert_dict_list_to_set_neighbors
from backend.app.repositories.game_repository import GameRepository
from backend.app.repositories.leaderboard_repository import LeaderboardRepository
from backend.app.repositories.statistics_repository import StatisticsRepository


class SolverService:
    """Service class for MRV-guided backtracking solver and game outcome persistence."""

    @staticmethod
    def solve(
        region_count: int,
        neighbors: Dict[int, List[int]],
        initial_colors: Optional[Dict[int, int]] = None,
        db: Optional[Session] = None,
    ) -> SolveResponse:
        """Execute MRV backtracking search and persist game outcome.

        Args:
            region_count: Total region count.
            neighbors: Adjacency graph.
            initial_colors: Optional starting colors.
            db: Optional database session.

        Returns:
            SolveResponse containing solution, step count, and execution time.
        """
        neighbors_set = convert_dict_list_to_set_neighbors(neighbors)
        region_colors: Dict[int, int] = dict(initial_colors) if initial_colors else {}
        steps_counter = [0]

        start_time = time.time()
        success = SolverService._backtrack(
            region_count=region_count,
            neighbors=neighbors_set,
            region_colors=region_colors,
            steps_counter=steps_counter,
        )
        elapsed_time = round(time.time() - start_time, 4)

        if success and db is not None:
            try:
                game_repo = GameRepository(db)
                leaderboard_repo = LeaderboardRepository(db)
                stats_repo = StatisticsRepository(db)

                difficulty_str = "Easy" if region_count <= 15 else ("Medium" if region_count <= 40 else "Hard")

                game = game_repo.record_game(
                    mode="AI",
                    winner="AI",
                    moves=steps_counter[0],
                    solve_time_seconds=elapsed_time,
                )

                leaderboard_repo.add_entry(
                    player_name="MRV Backtracking AI",
                    mode="AI",
                    difficulty=difficulty_str,
                    solve_time_seconds=elapsed_time,
                    moves=steps_counter[0],
                    game_id=game.id,
                )

                stats_repo.record_game_finish(winner="AI", solve_time=elapsed_time)
            except Exception:
                pass  # Graceful fallback if database persistence fails

        return SolveResponse(
            solved=success,
            solution=region_colors,
            steps=steps_counter[0],
            execution_time_seconds=elapsed_time,
        )

    @staticmethod
    def _backtrack(
        region_count: int,
        neighbors: Dict[int, Set[int]],
        region_colors: Dict[int, int],
        steps_counter: List[int],
    ) -> bool:
        """Recursive backtracking core using MRV variable selection."""
        if len(region_colors) == region_count:
            return True

        region = select_mrv_region(region_count, neighbors, region_colors)
        if region is None:
            return False

        for color in range(NUM_COLORS):
            if is_valid_color(region, color, region_colors, neighbors):
                region_colors[region] = color
                steps_counter[0] += 1

                if SolverService._backtrack(region_count, neighbors, region_colors, steps_counter):
                    return True

                del region_colors[region]

        return False

    @staticmethod
    def get_hint(
        region_count: int,
        neighbors: Dict[int, List[int]],
        current_colors: Dict[int, int],
    ) -> HintResponse:
        """Generate the next recommended move using the MRV heuristic."""
        neighbors_set = convert_dict_list_to_set_neighbors(neighbors)
        recommended_region = select_mrv_region(region_count, neighbors_set, current_colors)

        if recommended_region is None:
            return HintResponse(recommended_region=None, valid_colors=[])

        valid_colors = [
            color
            for color in range(NUM_COLORS)
            if is_valid_color(recommended_region, color, current_colors, neighbors_set)
        ]

        return HintResponse(
            recommended_region=recommended_region,
            valid_colors=valid_colors,
        )
