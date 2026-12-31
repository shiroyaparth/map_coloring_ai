"""Helper utility functions shared across modules."""


def clamp(value: float, min_value: float, max_value: float) -> float:
    """Clamp a numerical value to an inclusive range [min_value, max_value].

    Args:
        value: The number to clamp.
        min_value: Lower bound.
        max_value: Upper bound.

    Returns:
        The clamped value.
    """
    return max(min_value, min(value, max_value))
