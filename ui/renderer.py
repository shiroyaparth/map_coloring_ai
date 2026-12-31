"""Map rendering module for Pygame display."""

import pygame
from typing import Tuple

from config import (
    BACKGROUND_COLOR,
    EDGE_COLOR,
    REGION_BORDER_COLOR,
    HIGHLIGHT_COLOR,
    COLORS,
    SHADE_MAX,
    SHADE_MIN,
    SHADE_PER_NEIGHBOR,
)
from core.camera import Camera
from core.game import GameState

RGBColor = Tuple[int, int, int]


class MapRenderer:
    """Renders the Voronoi region polygons, adjacency graph connections, and highlights."""

    def __init__(self, screen: pygame.Surface, camera: Camera) -> None:
        """Initialize renderer.

        Args:
            screen: Main Pygame display surface.
            camera: Camera instance for transforming world coordinates to screen.
        """
        self.screen: pygame.Surface = screen
        self.camera: Camera = camera

    def draw(self, game_state: GameState) -> None:
        """Draw the complete map frame (background, connection lines, region polygons).

        Args:
            game_state: Current GameState instance.
        """
        self.screen.fill(BACKGROUND_COLOR)
        self._draw_connections(game_state)
        self._draw_regions(game_state)

    def _draw_connections(self, game_state: GameState) -> None:
        """Draw line segments connecting region centroids of adjacent regions."""
        if not game_state.map_graph:
            return

        for r1, r2 in game_state.map_graph.unique_edges:
            p1 = self.camera.world_to_screen(game_state.centroids[r1])
            p2 = self.camera.world_to_screen(game_state.centroids[r2])
            pygame.draw.line(self.screen, EDGE_COLOR, p1, p2, 1)

    def _draw_regions(self, game_state: GameState) -> None:
        """Draw filled region polygons, borders, and active AI search highlight."""
        for region_id, polygon in enumerate(game_state.regions):
            color = self._get_region_color(region_id, game_state)
            screen_polygon = self.camera.transform_polygon(polygon)

            pygame.draw.polygon(self.screen, color, screen_polygon)
            pygame.draw.polygon(self.screen, REGION_BORDER_COLOR, screen_polygon, 1)

            if region_id == game_state.current_region:
                pygame.draw.polygon(self.screen, HIGHLIGHT_COLOR, screen_polygon, 3)

    def _get_region_color(self, region_id: int, game_state: GameState) -> RGBColor:
        """Determine region fill color (assigned color or degree-based gray shading).

        Args:
            region_id: Region ID.
            game_state: Current GameState instance.

        Returns:
            RGB color tuple.
        """
        if region_id in game_state.region_color:
            return COLORS[game_state.region_color[region_id]]

        difficulty = game_state.difficulty.get(region_id, 0)
        shade = SHADE_MAX - (difficulty * SHADE_PER_NEIGHBOR)
        shade = max(SHADE_MIN, shade)
        return (shade, shade, shade)
