"""Statistics ORM Model."""

from datetime import datetime
import uuid
from sqlalchemy import Column, String, Integer, Float, DateTime
from backend.app.core.database import Base


class Statistics(Base):
    """Statistics entity table for aggregating platform-wide performance metrics."""

    __tablename__ = "statistics"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    total_maps_generated = Column(Integer, default=0, nullable=False)
    total_games_played = Column(Integer, default=0, nullable=False)
    human_wins = Column(Integer, default=0, nullable=False)
    ai_wins = Column(Integer, default=0, nullable=False)
    avg_ai_time = Column(Float, default=0.0, nullable=False)
    avg_human_time = Column(Float, default=0.0, nullable=False)

    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow, nullable=False)
