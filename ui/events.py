"""Input handler module translating raw Pygame events into game and camera actions."""

from typing import Callable, Optional
import pygame

from config import (
    ZOOM_MIN,
    ZOOM_MAX,
    ZOOM_STEP,
    EASY_POINTS,
    MEDIUM_POINTS,
    HARD_POINTS,
)
from core.camera import Camera
from core.game import GameState
from map.geometry import point_in_polygon


class InputHandler:
    """Processes Pygame events for player controls, menu shortcuts, and viewport interaction."""

    def __init__(
        self,
        game_state: GameState,
        camera: Camera,
        redraw_callback: Optional[Callable[[], None]] = None,
    ) -> None:
        """Initialize input handler.

        Args:
            game_state: GameState instance to mutate.
            camera: Camera instance for zoom/pan interaction.
            redraw_callback: Function called to re-render frame during AI animation.
        """
        self.game_state: GameState = game_state
        self.camera: Camera = camera
        self.redraw_callback: Optional[Callable[[], None]] = redraw_callback

    def process_events(self) -> bool:
        """Process all pending events in the Pygame event queue.

        Returns:
            False if a QUIT signal is received, True to keep the loop running.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False

            if event.type == pygame.KEYDOWN:
                self._handle_keydown(event)

            elif event.type == pygame.MOUSEWHEEL:
                self._handle_mouse_wheel(event)

            elif event.type == pygame.MOUSEBUTTONDOWN:
                self._handle_mouse_down(event)

            elif event.type == pygame.MOUSEBUTTONUP:
                self._handle_mouse_up(event)

            elif event.type == pygame.MOUSEMOTION:
                self._handle_mouse_motion(event)

        return True

    def _handle_keydown(self, event: pygame.event.Event) -> None:
        """Handle keyboard key presses."""
        game = self.game_state

        color_key_map = {
            pygame.K_1: 0,
            pygame.K_2: 1,
            pygame.K_3: 2,
            pygame.K_4: 3,
        }
        if event.key in color_key_map:
            game.set_selected_color(color_key_map[event.key])
            return

        difficulty_key_map = {
            pygame.K_5: EASY_POINTS,
            pygame.K_6: MEDIUM_POINTS,
            pygame.K_7: HARD_POINTS,
        }
        if event.key in difficulty_key_map:
            game.set_difficulty(difficulty_key_map[event.key])
            return

        if event.key == pygame.K_r:
            game.reset()
        elif event.key == pygame.K_h:
            game.enter_human_mode()
        elif event.key == pygame.K_a:
            game.enter_ai_mode()
        elif event.key == pygame.K_n:
            game.new_map()
        elif event.key == pygame.K_SPACE:
            game.run_ai_solve(on_step=self.redraw_callback)

    def _handle_mouse_wheel(self, event: pygame.event.Event) -> None:
        """Handle mouse wheel zooming."""
        mouse_pos = pygame.mouse.get_pos()
        zoom_delta = event.y * ZOOM_STEP
        self.camera.zoom_at(mouse_pos, zoom_delta, ZOOM_MIN, ZOOM_MAX)

    def _handle_mouse_down(self, event: pygame.event.Event) -> None:
        """Handle mouse button click events."""
        if event.button == 1 and not self.game_state.ai_mode:
            self._handle_human_region_click()

        if event.button in (2, 3):
            self.camera.dragging = True

    def _handle_mouse_up(self, event: pygame.event.Event) -> None:
        """Handle mouse button release events."""
        if event.button in (2, 3):
            self.camera.dragging = False

    def _handle_mouse_motion(self, event: pygame.event.Event) -> None:
        """Handle mouse movement for panning."""
        if self.camera.dragging:
            dx, dy = event.rel
            self.camera.pan(dx, dy)

    def _handle_human_region_click(self) -> None:
        """Detect which region was clicked under the mouse cursor and color it."""
        cursor_pos = pygame.mouse.get_pos()

        for region_id, polygon in enumerate(self.game_state.regions):
            screen_polygon = self.camera.transform_polygon(polygon)
            if point_in_polygon(cursor_pos, screen_polygon):
                self.game_state.color_region_at(region_id)
                break
