"""Backtracking solver implementation for AI map coloring."""

from typing import Callable, Optional
import pygame

from config import AI_STEP_DELAY_MS, NUM_COLORS
from ai.heuristics import select_mrv_region
from ai.validator import is_valid_color


class BacktrackingSolver:
    """Recursive MRV-guided backtracking CSP solver with step-by-step UI animation."""

    def __init__(self, game_state: "GameState", on_step: Optional[Callable[[], None]] = None) -> None:
        """Initialize the solver.

        Args:
            game_state: GameState instance containing map structure and color state.
            on_step: Optional callback invoked after each assignment to trigger screen refresh.
        """
        self.game_state = game_state
        self.on_step = on_step

    def solve(self) -> bool:
        """Run the backtracking search to assign colors to all regions.

        Returns:
            True if a complete valid assignment was found, False otherwise.
        """
        state = self.game_state

        if len(state.region_color) == state.region_count:
            return True

        region = select_mrv_region(state.region_count, state.neighbors, state.region_color)
        if region is None:
            return False

        state.current_region = region

        for color in range(NUM_COLORS):
            if is_valid_color(region, color, state.region_color, state.neighbors):
                state.region_color[region] = color
                state.steps += 1

                if self.on_step:
                    self.on_step()

                pygame.time.delay(AI_STEP_DELAY_MS)

                if self.solve():
                    return True

                del state.region_color[region]

        return False
