"""Generic Base Repository Pattern implementation."""

from typing import TypeVar, Generic, Type, List, Optional
from sqlalchemy.orm import Session

T = TypeVar("T")


class BaseRepository(Generic[T]):
    """Generic repository implementation providing standard CRUD data access methods."""

    def __init__(self, model_class: Type[T], db: Session) -> None:
        self.model_class = model_class
        self.db = db

    def get_by_id(self, id_val: str) -> Optional[T]:
        """Fetch a single record by primary key."""
        return self.db.query(self.model_class).filter(self.model_class.id == id_val).first()

    def get_all(self, skip: int = 0, limit: int = 100) -> List[T]:
        """Fetch all records with pagination."""
        return self.db.query(self.model_class).offset(skip).limit(limit).all()

    def create(self, entity: T) -> T:
        """Create and commit a new entity record."""
        self.db.add(entity)
        self.db.commit()
        self.db.refresh(entity)
        return entity

    def update(self, entity: T) -> T:
        """Update an existing entity record."""
        self.db.commit()
        self.db.refresh(entity)
        return entity

    def delete(self, id_val: str) -> bool:
        """Delete a record by primary key."""
        record = self.get_by_id(id_val)
        if record:
            self.db.delete(record)
            self.db.commit()
            return True
        return False
