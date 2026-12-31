"""Leaderboard and Statistics API router."""

from typing import List, Optional
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel

from backend.app.core.database import get_db
from backend.app.repositories.leaderboard_repository import LeaderboardRepository
from backend.app.repositories.statistics_repository import StatisticsRepository

router = APIRouter(tags=["Leaderboard & Statistics"])


class LeaderboardEntryResponse(BaseModel):
    id: str
    player_name: str
    mode: str
    difficulty: str
    solve_time_seconds: float
    moves: int
    created_at: str

    class Config:
        from_attributes = True


class StatisticsResponse(BaseModel):
    total_maps_generated: int
    total_games_played: int
    human_wins: int
    ai_wins: int
    avg_ai_time: float
    avg_human_time: float


@router.get(
    "/leaderboard",
    response_model=List[LeaderboardEntryResponse],
    summary="Get High Scores Leaderboard",
    description="Returns top leaderboard entries ordered by solve time.",
)
def get_leaderboard(limit: int = 10, db: Session = Depends(get_db)):
    """Fetch top leaderboard entries."""
    repo = LeaderboardRepository(db)
    entries = repo.get_top_entries(limit=limit)
    return [
        LeaderboardEntryResponse(
            id=entry.id,
            player_name=entry.player_name,
            mode=entry.mode,
            difficulty=entry.difficulty,
            solve_time_seconds=entry.solve_time_seconds,
            moves=entry.moves,
            created_at=entry.created_at.isoformat(),
        )
        for entry in entries
    ]


@router.get(
    "/statistics",
    response_model=StatisticsResponse,
    summary="Get Aggregated Platform Statistics",
    description="Returns platform-wide summary metrics.",
)
def get_statistics(db: Session = Depends(get_db)):
    """Fetch aggregated statistics."""
    repo = StatisticsRepository(db)
    stats = repo.get_or_create()
    return StatisticsResponse(
        total_maps_generated=stats.total_maps_generated,
        total_games_played=stats.total_games_played,
        human_wins=stats.human_wins,
        ai_wins=stats.ai_wins,
        avg_ai_time=round(stats.avg_ai_time, 4),
        avg_human_time=round(stats.avg_human_time, 4),
    )
