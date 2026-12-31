"""Camera module handling zoom, panning, and coordinate transformation."""

from typing import List, Tuple
from utils.helpers import clamp

Point = Tuple[float, float]
Polygon = List[Point]


class Camera:
    """Manages 2D viewport transformations (zoom scale and pan offsets)."""

    def __init__(self, zoom: float = 1.0, offset_x: float = 0.0, offset_y: float = 0.0) -> None:
        """Initialize camera state.

        Args:
            zoom: Initial zoom multiplier (1.0 = default scale).
            offset_x: Horizontal pan offset in screen coordinates.
            offset_y: Vertical pan offset in screen coordinates.
        """
        self.zoom: float = zoom
        self.offset_x: float = offset_x
        self.offset_y: float = offset_y
        self.dragging: bool = False

    def world_to_screen(self, point: Point) -> Point:
        """Transform world space (x, y) coordinates to screen space.

        Args:
            point: World coordinate tuple (x, y).

        Returns:
            Screen coordinate tuple (screen_x, screen_y).
        """
        x, y = point
        return (x * self.zoom) + self.offset_x, (y * self.zoom) + self.offset_y

    def transform_polygon(self, polygon: Polygon) -> Polygon:
        """Transform all vertices of a polygon from world space to screen space.

        Args:
            polygon: List of world space vertex coordinates.

        Returns:
            List of screen space vertex coordinates.
        """
        return [self.world_to_screen(point) for point in polygon]

    def zoom_at(self, mouse_pos: Point, zoom_delta: float, zoom_min: float, zoom_max: float) -> None:
        """Zoom in or out centered at the mouse cursor position.

        Args:
            mouse_pos: Mouse cursor screen position (x, y).
            zoom_delta: Change in zoom level.
            zoom_min: Minimum allowed zoom limit.
            zoom_max: Maximum allowed zoom limit.
        """
        mouse_x, mouse_y = mouse_pos
        old_zoom = self.zoom
        self.zoom = clamp(self.zoom + zoom_delta, zoom_min, zoom_max)

        if old_zoom > 0:
            scale_factor = self.zoom / old_zoom
            self.offset_x = mouse_x - (mouse_x - self.offset_x) * scale_factor
            self.offset_y = mouse_y - (mouse_y - self.offset_y) * scale_factor

    def pan(self, dx: float, dy: float) -> None:
        """Pan the viewport by delta screen movement.

        Args:
            dx: Horizontal mouse movement delta.
            dy: Vertical mouse movement delta.
        """
        self.offset_x += dx
        self.offset_y += dy

    def reset(self) -> None:
        """Reset camera zoom and pan offsets to initial default state."""
        self.zoom = 1.0
        self.offset_x = 0.0
        self.offset_y = 0.0
        self.dragging = False
