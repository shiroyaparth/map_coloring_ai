"""StatisticsRepository implementation."""

from typing import Optional
from sqlalchemy.orm import Session
from backend.app.models.statistics import Statistics
from backend.app.repositories.base import BaseRepository


class StatisticsRepository(BaseRepository[Statistics]):
    """Data access repository for Statistics aggregation."""

    def __init__(self, db: Session) -> None:
        super().__init__(Statistics, db)

    def get_or_create(self) -> Statistics:
        """Get the singleton statistics summary row or initialize it."""
        stats = self.db.query(Statistics).first()
        if not stats:
            stats = Statistics(
                total_maps_generated=0,
                total_games_played=0,
                human_wins=0,
                ai_wins=0,
                avg_ai_time=0.0,
                avg_human_time=0.0,
            )
            stats = self.create(stats)
        return stats

    def increment_maps_generated(self) -> Statistics:
        """Increment count of maps generated."""
        stats = self.get_or_create()
        stats.total_maps_generated += 1
        return self.update(stats)

    def record_game_finish(self, winner: str, solve_time: float) -> Statistics:
        """Record game outcome stats."""
        stats = self.get_or_create()
        stats.total_games_played += 1

        if winner == "Human":
            stats.human_wins += 1
            if stats.human_wins == 1:
                stats.avg_human_time = solve_time
            else:
                stats.avg_human_time = (stats.avg_human_time * (stats.human_wins - 1) + solve_time) / stats.human_wins
        else:
            stats.ai_wins += 1
            if stats.ai_wins == 1:
                stats.avg_ai_time = solve_time
            else:
                stats.avg_ai_time = (stats.avg_ai_time * (stats.ai_wins - 1) + solve_time) / stats.ai_wins

        return self.update(stats)
