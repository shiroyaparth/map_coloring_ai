"""UserRepository implementation."""

from typing import Optional
from sqlalchemy.orm import Session
from backend.app.models.user import User
from backend.app.repositories.base import BaseRepository


class UserRepository(BaseRepository[User]):
    """Data access repository for Users."""

    def __init__(self, db: Session) -> None:
        super().__init__(User, db)

    def get_by_username(self, username: str) -> Optional[User]:
        """Fetch user record by username."""
        return self.db.query(User).filter(User.username == username).first()
