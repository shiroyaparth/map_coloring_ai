"""GameRepository implementation."""

from typing import List
from sqlalchemy.orm import Session
from backend.app.models.game import Game
from backend.app.repositories.base import BaseRepository


class GameRepository(BaseRepository[Game]):
    """Data access repository for Games."""

    def __init__(self, db: Session) -> None:
        super().__init__(Game, db)

    def get_by_mode(self, mode: str) -> List[Game]:
        """Fetch all games by play mode (Human or AI)."""
        return self.db.query(Game).filter(Game.mode == mode).all()

    def record_game(
        self,
        mode: str,
        winner: str,
        moves: int,
        solve_time_seconds: float,
        map_id: str = None,
        user_id: str = None,
    ) -> Game:
        """Create and persist a completed game record."""
        game = Game(
            user_id=user_id,
            map_id=map_id,
            mode=mode,
            winner=winner,
            moves=moves,
            solve_time_seconds=solve_time_seconds,
            completed=True,
        )
        return self.create(game)
