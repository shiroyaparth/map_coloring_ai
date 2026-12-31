"""Games ORM Model."""

from datetime import datetime
import uuid
from sqlalchemy import Column, String, Integer, Float, Boolean, ForeignKey, DateTime
from backend.app.core.database import Base


class Game(Base):
    """Games entity table storing play metrics, winner, moves, and solve times."""

    __tablename__ = "games"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = Column(String(36), ForeignKey("users.id"), nullable=True)
    map_id = Column(String(36), ForeignKey("maps.id"), nullable=True)

    mode = Column(String(20), nullable=False, default="Human")  # Human or AI
    winner = Column(String(20), nullable=False, default="Human") # Human or AI
    moves = Column(Integer, nullable=False, default=0)
    solve_time_seconds = Column(Float, nullable=False, default=0.0)
    completed = Column(Boolean, nullable=False, default=True)

    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
