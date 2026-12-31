"""GameState module encapsulating all active game state and operations."""

from typing import Callable, Dict, List, Optional, Set, Tuple
from config import DEFAULT_POINTS
from map.generator import generate_voronoi_map
from map.geometry import Polygon, polygon_centroid
from map.graph import MapGraph
from ai.validator import is_valid_color, is_map_solved
from ai.solver import BacktrackingSolver
from utils.timer import Timer

Point = Tuple[float, float]


class GameState:
    """Encapsulates map data, region coloring, mode, timing, and solver integration."""

    def __init__(self) -> None:
        """Initialize game state with default settings and generate the initial map."""
        self.points: int = DEFAULT_POINTS

        self.regions: List[Polygon] = []
        self.map_graph: Optional[MapGraph] = None
        self.centroids: List[Point] = []

        self.region_color: Dict[int, int] = {}
        self.selected_color: int = 0

        self.steps: int = 0
        self.solved: bool = False
        self.ai_mode: bool = False
        self.current_region: Optional[int] = None

        self.ai_time: float = 0.0
        self.human_time: float = 0.0
        self.ai_timer: Timer = Timer()
        self.human_timer: Timer = Timer()

        self.new_map()

    @property
    def region_count(self) -> int:
        """Get the total number of regions in the current map.

        Returns:
            Number of regions.
        """
        return self.map_graph.region_count if self.map_graph else 0

    @property
    def neighbors(self) -> Dict[int, Set[int]]:
        """Get the region adjacency map.

        Returns:
            Dictionary mapping region ID to neighbor IDs.
        """
        return self.map_graph.neighbors if self.map_graph else {}

    @property
    def difficulty(self) -> Dict[int, int]:
        """Get region neighbor count (degree) dictionary.

        Returns:
            Dictionary mapping region ID to degree.
        """
        return self.map_graph.difficulty if self.map_graph else {}

    def new_map(self, points: Optional[int] = None) -> None:
        """Generate a new map using Voronoi tessellation.

        Args:
            points: Optional seed point count to override current setting.
        """
        if points is not None:
            self.points = points

        self.regions, self.map_graph = generate_voronoi_map(self.points)

        # Precompute region centroids once per map generation to optimize rendering
        self.centroids = [polygon_centroid(poly) for poly in self.regions]

        self.region_color = {}
        self.steps = 0
        self.solved = False
        self.current_region = None
        self.ai_time = 0.0
        self.human_time = 0.0
        self.ai_timer.reset()
        self.human_timer.reset()

    def set_difficulty(self, points: int) -> None:
        """Change map difficulty by generating a new map with a specific seed point count.

        Args:
            points: Seed point count (e.g. EASY_POINTS, MEDIUM_POINTS, HARD_POINTS).
        """
        self.new_map(points)

    def reset(self) -> None:
        """Clear assigned region colors and timing while preserving current map layout."""
        self.region_color.clear()
        self.steps = 0
        self.solved = False
        self.current_region = None
        self.ai_time = 0.0
        self.human_time = 0.0
        self.ai_timer.reset()
        self.human_timer.reset()

    def enter_human_mode(self) -> None:
        """Switch game to Human Mode and start the human timer."""
        self.ai_mode = False
        self.human_timer.start()

    def enter_ai_mode(self) -> None:
        """Switch game to AI Mode."""
        self.ai_mode = True

    def set_selected_color(self, color_index: int) -> None:
        """Set active color index selected by player.

        Args:
            color_index: Integer index (0: Red, 1: Green, 2: Blue, 3: Yellow).
        """
        self.selected_color = color_index

    def is_region_valid(self, region: int, color: int) -> bool:
        """Check if assigning color to region violates neighbor constraints.

        Args:
            region: Region ID.
            color: Color index.

        Returns:
            True if valid, False otherwise.
        """
        return is_valid_color(region, color, self.region_color, self.neighbors)

    def check_solved(self) -> bool:
        """Check if all map regions are validly colored.

        Returns:
            True if map is solved.
        """
        return is_map_solved(self.region_color, self.neighbors, self.region_count)

    def color_region_at(self, region: int) -> bool:
        """Color specified region with selected color if valid.

        Args:
            region: Target region ID.

        Returns:
            True if this action solved the map, False otherwise.
        """
        if not self.human_timer.is_running() and not self.solved:
            self.human_timer.start()

        if not self.is_region_valid(region, self.selected_color):
            return False

        self.region_color[region] = self.selected_color

        if self.check_solved():
            self.solved = True
            if self.human_timer.is_running():
                self.human_time = self.human_timer.stop()
            return True

        return False

    def run_ai_solve(self, on_step: Optional[Callable[[], None]] = None) -> bool:
        """Run the AI backtracking solver with real-time UI animation.

        Args:
            on_step: Callback function invoked per search step to update screen.

        Returns:
            True if solution was found.
        """
        self.region_color.clear()
        self.steps = 0
        self.current_region = None

        solver = BacktrackingSolver(self, on_step=on_step)

        self.ai_timer.start()
        success = solver.solve()
        self.ai_time = self.ai_timer.stop()

        if success or len(self.region_color) == self.region_count:
            self.solved = True

        return success
