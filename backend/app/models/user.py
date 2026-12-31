"""Users ORM Model."""

from datetime import datetime
import uuid
from sqlalchemy import Column, String, DateTime
from backend.app.core.database import Base


class User(Base):
    """Users entity table."""

    __tablename__ = "users"

    id = Column(String(36), primary_key=True, default=lambda: str(uuid.uuid4()))
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    created_at = Column(DateTime, default=datetime.utcnow, nullable=False)
