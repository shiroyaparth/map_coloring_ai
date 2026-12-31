"""FastAPI Main Application Module with Database Integration."""

import sys
import os
import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

# Ensure backend package can locate root project modules
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))

from backend.app.core.database import engine, Base
from backend.app.api.health import router as health_router
from backend.app.api.map import router as map_router
from backend.app.api.solver import router as solver_router
from backend.app.api.validate import router as validate_router
from backend.app.api.leaderboard import router as leaderboard_router

# Create database tables automatically if missing
try:
    Base.metadata.create_all(bind=engine)
except Exception:
    pass

app = FastAPI(
    title="AI Map Coloring API with Database",
    description=(
        "REST API backend for Voronoi map generation, constraint validation, "
        "MRV heuristic hints, backtracking AI map coloring solver, and PostgreSQL persistence."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
    openapi_url="/openapi.json",
)

# Enable CORS for frontend integrations
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API routers
app.include_router(health_router)
app.include_router(map_router)
app.include_router(solver_router)
app.include_router(validate_router)
app.include_router(leaderboard_router)


if __name__ == "__main__":
    uvicorn.run("backend.app.main:app", host="0.0.0.0", port=8000, reload=True)
