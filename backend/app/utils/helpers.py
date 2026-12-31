"""Helper utilities for type conversions and data serialization."""

from typing import Dict, List, Set


def convert_set_neighbors_to_dict_list(neighbors: Dict[int, Set[int]]) -> Dict[int, List[int]]:
    """Convert neighbor set dict {int: set[int]} to JSON-serializable dict {int: list[int]}.

    Args:
        neighbors: Adjacency dictionary with set values.

    Returns:
        Adjacency dictionary with sorted list values.
    """
    return {r: sorted(list(adj)) for r, adj in neighbors.items()}


def convert_dict_list_to_set_neighbors(neighbors: Dict[int, List[int]]) -> Dict[int, Set[int]]:
    """Convert neighbor dict {int: list[int]} back to set dictionary {int: set[int]}.

    Args:
        neighbors: Adjacency dictionary with list values.

    Returns:
        Adjacency dictionary with set values.
    """
    return {int(r): set(adj) for r, adj in neighbors.items()}
