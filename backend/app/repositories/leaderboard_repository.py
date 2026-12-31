"""LeaderboardRepository implementation."""

from typing import List
from sqlalchemy.orm import Session
from backend.app.models.leaderboard import Leaderboard
from backend.app.repositories.base import BaseRepository


class LeaderboardRepository(BaseRepository[Leaderboard]):
    """Data access repository for Leaderboard entries."""

    def __init__(self, db: Session) -> None:
        super().__init__(Leaderboard, db)

    def get_top_entries(self, limit: int = 10) -> List[Leaderboard]:
        """Fetch top leaderboard entries ordered by fastest solve time."""
        return (
            self.db.query(Leaderboard)
            .order_by(Leaderboard.solve_time_seconds.asc())
            .limit(limit)
            .all()
        )

    def add_entry(
        self,
        player_name: str,
        mode: str,
        difficulty: str,
        solve_time_seconds: float,
        moves: int,
        game_id: str = None,
    ) -> Leaderboard:
        """Add a new high-score record to the leaderboard."""
        entry = Leaderboard(
            game_id=game_id,
            player_name=player_name,
            mode=mode,
            difficulty=difficulty,
            solve_time_seconds=solve_time_seconds,
            moves=moves,
        )
        return self.create(entry)
