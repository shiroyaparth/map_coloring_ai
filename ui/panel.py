"""Side panel UI module rendering stats, control legend, and solved banner."""

from typing import List
import pygame

from config import (
    UI_PANEL_X,
    UI_PANEL_WIDTH,
    HEIGHT,
    UI_BG_COLOR,
    UI_TEXT_COLOR,
    UI_TITLE_POS,
    UI_TEXT_START_Y,
    UI_TEXT_X,
    UI_LINE_HEIGHT,
    SOLVED_BOX,
    SOLVED_BG_COLOR,
    SOLVED_TEXT_CENTER,
)
from core.game import GameState


class SidePanel:
    """Renders the information panel, keyboard control hints, and victory banner."""

    def __init__(self, screen: pygame.Surface, font: pygame.font.Font, big_font: pygame.font.Font) -> None:
        """Initialize panel renderer.

        Args:
            screen: Main display surface.
            font: Standard size Pygame font.
            big_font: Large size Pygame font for titles and banners.
        """
        self.screen: pygame.Surface = screen
        self.font: pygame.font.Font = font
        self.big_font: pygame.font.Font = big_font

    def draw(self, game_state: GameState) -> None:
        """Render side panel rectangle, title, status lines, and solved status.

        Args:
            game_state: Current GameState instance.
        """
        pygame.draw.rect(self.screen, UI_BG_COLOR, (UI_PANEL_X, 0, UI_PANEL_WIDTH, HEIGHT))

        title_surface = self.big_font.render("MAP AI", True, UI_TEXT_COLOR)
        self.screen.blit(title_surface, UI_TITLE_POS)

        y = UI_TEXT_START_Y
        for line in self._get_panel_text_lines(game_state):
            text_surface = self.font.render(line, True, UI_TEXT_COLOR)
            self.screen.blit(text_surface, (UI_TEXT_X, y))
            y += UI_LINE_HEIGHT

        if game_state.solved:
            self._draw_solved_banner()

    def _get_panel_text_lines(self, game_state: GameState) -> List[str]:
        """Construct status information and control legend lines.

        Args:
            game_state: Current GameState instance.

        Returns:
            List of text strings to render sequentially.
        """
        return [
            f"Mode: {'AI' if game_state.ai_mode else 'Human'}",
            f"Regions: {game_state.region_count}",
            f"AI Steps: {game_state.steps}",
            f"AI Time: {round(game_state.ai_time, 2)}s",
            f"Human Time: {round(game_state.human_time, 2)}s",
            "",
            "Controls:",
            "1-4 Color",
            "1 Red",
            "2 Green",
            "3 Blue",
            "4 Yellow",
            "SPACE AI Solve",
            "H Human Mode",
            "A AI Mode",
            "5 Easy (10 to 15)",
            "6 Medium (35 to 40)",
            "7 Hard (65 to 70)",
            "R Reset",
            "N New Map",
            "Wheel Zoom",
            "Right Drag",
        ]

    def _draw_solved_banner(self) -> None:
        """Render victory green rectangle and centered SOLVED! label."""
        pygame.draw.rect(self.screen, SOLVED_BG_COLOR, SOLVED_BOX)

        done_surface = self.big_font.render("SOLVED!", True, UI_TEXT_COLOR)
        done_rect = done_surface.get_rect(center=SOLVED_TEXT_CENTER)
        self.screen.blit(done_surface, done_rect)
