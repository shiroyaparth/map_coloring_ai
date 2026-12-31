"""Maps ORM Model."""

from datetime import datetime
import uuid
from sqlalchemy import Column, String, Integer, JSON, DateTime
from backend.app.core.database import Base


class MapModel(Base):
    """Maps entity table storing Voronoi polygon structures and seed difficulty."""

    __tablename__ = "maps"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    seed_points = Column(Integer, nullable=False, default=50)
    difficulty = Column(String(20), nullable=False, default="Medium")
    region_count = Column(Integer, nullable=False)
    map_data = Column(JSON, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
