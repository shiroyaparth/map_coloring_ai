"""SQLAlchemy Database Engine setup with connection pooling."""

import logging
from typing import Generator
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy import create_engine
from backend.app.core.config import settings

logger = logging.getLogger(__name__)

# Base class for SQLAlchemy ORM models
Base = declarative_base()

def create_db_engine():
    """Create SQLAlchemy engine with connection pooling and graceful SQLite fallback."""
    db_url = settings.DATABASE_URL
    try:
        if db_url.startswith("postgresql"):
            engine = create_engine(
                db_url,
                pool_size=settings.DB_POOL_SIZE,
                max_overflow=settings.DB_MAX_OVERFLOW,
                pool_recycle=settings.DB_POOL_RECYCLE,
                pool_pre_ping=True,
            )
            # Test database connection
            with engine.connect() as conn:
                logger.info("Successfully connected to PostgreSQL database!")
            return engine
    except Exception as e:
        logger.warning(f"PostgreSQL connection failed: {e}. Falling back to SQLite for local development.")

    # SQLite Fallback for local development if PostgreSQL is offline
    fallback_url = "sqlite:///./map_coloring.db"
    return create_engine(
        fallback_url,
        connect_args={"check_same_thread": False},
    )


engine = create_db_engine()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator:
    """Dependency generator yielding SQLAlchemy database sessions."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
