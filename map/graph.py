"""Graph representation for map region adjacency."""

from typing import Dict, List, Set, Tuple

Edge = Tuple[int, int]


class MapGraph:
    """Encapsulates region adjacency, difficulty metrics, and graph topology."""

    def __init__(self, region_count: int, neighbors: Dict[int, Set[int]]) -> None:
        """Initialize the region adjacency graph.

        Args:
            region_count: Total number of valid regions in the map.
            neighbors: Dictionary mapping region IDs to sets of adjacent region IDs.
        """
        self.region_count: int = region_count
        self.neighbors: Dict[int, Set[int]] = neighbors
        self.difficulty: Dict[int, int] = {i: len(neighbors[i]) for i in range(region_count)}
        self.unique_edges: List[Edge] = self._extract_unique_edges()

    def _extract_unique_edges(self) -> List[Edge]:
        """Extract a deduplicated list of undirected edges (r1, r2) where r1 < r2.

        This avoids drawing duplicate connection lines during rendering.

        Returns:
            List of unique (region_1, region_2) edge pairs.
        """
        edges: Set[Edge] = set()
        for r1, adjacent in self.neighbors.items():
            for r2 in adjacent:
                if r1 < r2:
                    edges.add((r1, r2))
                elif r2 < r1:
                    edges.add((r2, r1))
        return list(edges)

    def get_neighbors(self, region_id: int) -> Set[int]:
        """Get neighboring region IDs for a given region.

        Args:
            region_id: Target region ID.

        Returns:
            Set of adjacent region IDs.
        """
        return self.neighbors.get(region_id, set())

    def get_degree(self, region_id: int) -> int:
        """Get neighbor count (degree) for a given region.

        Args:
            region_id: Target region ID.

        Returns:
            Number of neighboring regions.
        """
        return self.difficulty.get(region_id, 0)
