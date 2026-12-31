"""Leaderboard ORM Model."""

from datetime import datetime
import uuid
from sqlalchemy import Column, String, Integer, Float, ForeignKey, DateTime
from backend.app.core.database import Base


class Leaderboard(Base):
    """Leaderboard entity table."""

    __tablename__ = "leaderboard"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    game_id = Column(String(36), ForeignKey("games.id"), nullable=True)
    user_id = Column(String(36), ForeignKey("users.id"), nullable=True)

    player_name = Column(String(50), nullable=False)
    mode = Column(String(20), nullable=False)
    difficulty = Column(String(20), nullable=False)
    solve_time_seconds = Column(Float, nullable=False)
    moves = Column(Integer, nullable=False)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
