"""Stopwatch utility to track AI and Human solving durations."""

import time
from typing import Optional


class Timer:
    """Simple high-resolution stopwatch for measuring elapsed execution time."""

    def __init__(self) -> None:
        self._start_time: Optional[float] = None
        self.elapsed: float = 0.0

    def start(self) -> None:
        """Start or restart the stopwatch timer."""
        self._start_time = time.time()

    def stop(self) -> float:
        """Stop the stopwatch and return total elapsed time in seconds.

        Returns:
            Total elapsed seconds recorded by the timer.
        """
        if self._start_time is not None:
            self.elapsed = time.time() - self._start_time
            self._start_time = None
        return self.elapsed

    def reset(self) -> None:
        """Reset elapsed time and stop timer."""
        self._start_time = None
        self.elapsed = 0.0

    def is_running(self) -> bool:
        """Check whether the timer is currently running.

        Returns:
            True if the timer is actively counting time.
        """
        return self._start_time is not None

    def get_elapsed(self) -> float:
        """Get current elapsed time without stopping the timer.

        Returns:
            Elapsed time in seconds so far.
        """
        if self._start_time is not None:
            return time.time() - self._start_time
        return self.elapsed
