"""AI Map Coloring Application.

Entry point for launching the AI Map Coloring game and CSP solver interface.
To run the project: `python main.py`
"""

import sys
import pygame

from config import WIDTH, HEIGHT, WINDOW_TITLE, FPS, FONT_SIZE, BIG_FONT_SIZE
from core.game import GameState
from core.camera import Camera
from ui.renderer import MapRenderer
from ui.panel import SidePanel
from ui.events import InputHandler


def main() -> None:
    """Initialize Pygame display, construct components, and run the main loop."""
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption(WINDOW_TITLE)
    clock = pygame.time.Clock()

    font = pygame.font.SysFont(None, FONT_SIZE)
    big_font = pygame.font.SysFont(None, BIG_FONT_SIZE)

    game_state = GameState()
    camera = Camera()

    map_renderer = MapRenderer(screen, camera)
    side_panel = SidePanel(screen, font, big_font)

    def redraw() -> None:
        """Render a full frame. Also used as the step callback during AI solve animation."""
        map_renderer.draw(game_state)
        side_panel.draw(game_state)
        pygame.display.flip()

    input_handler = InputHandler(game_state, camera, redraw_callback=redraw)

    running = True
    while running:
        running = input_handler.process_events()
        redraw()
        clock.tick(FPS)

    pygame.quit()
    sys.exit(0)


if __name__ == "__main__":
    main()
