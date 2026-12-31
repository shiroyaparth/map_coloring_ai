# 🎨 AI Map Coloring Platform & CSP Solver Engine

An enterprise-grade, full-stack Artificial Intelligence platform demonstrating Constraint Satisfaction Problems (CSP) using **SciPy Voronoi tessellation**, **Minimum Remaining Values (MRV)** heuristic search, **FastAPI**, **PostgreSQL**, **SQLAlchemy ORM**, and a modern **Vanilla HTML5/CSS3/JS Glassmorphism Frontend**.

---

## 🚀 Key Architectural Features

- 🤖 **MRV + Backtracking Search Engine**: Decoupled, fail-fast CSP solver algorithm prioritizing the most constrained variables first.
- 🗺️ **Procedural Voronoi Map Generator**: Generates 2D planar maps with random point seeds using SciPy spatial geometry.
- ⚡ **FastAPI REST API**: High-performance backend providing endpoints for map generation, constraint validation, next-move hints, and solving.
- 🗄️ **PostgreSQL & Repository Pattern**: Clean data access layer storing user sessions, map JSON structures, game metrics, leaderboard benchmarks, and platform analytics.
- 💻 **Modern Glassmorphism Frontend**: Responsive Single Page Application (SPA) built with Vanilla HTML5, CSS3, and ES Modules.
- 🎮 **Pygame Desktop Client**: Native Python desktop interface preserving 100% of original keyboard shortcuts, pan/zoom, and live solving animations.

---

## 📁 Repository Structure

```
map_coloring_ai/
├── main.py                     # Native Pygame Desktop Game Entry Point
├── config.py                   # Central Game & Display Configuration
├── requirements.txt            # Root Project Dependencies
├── README.md                   # Platform Documentation
├── .env                        # Environment Variables
├── .env.example                # Sample Environment Template
├── ai/                         # Core AI Package
│   ├── heuristics.py           # MRV Variable Selection Heuristic
│   ├── solver.py               # Backtracking Search Solver
│   └── validator.py            # Map Coloring Constraint Checking
├── core/                       # Core Desktop Application Engine
│   ├── camera.py               # 2D Viewport Zoom & Pan Transformations
│   └── game.py                 # GameState Manager & Stopwatch Timers
├── map/                        # Spatial Geometry & Graph Topology
│   ├── generator.py            # SciPy Voronoi Map Generator
│   ├── geometry.py             # Point-in-Polygon & Centroid Math
│   └── graph.py                # Region Adjacency Graph Representation
├── ui/                         # Desktop Pygame UI
│   ├── events.py               # Pygame Event Listener & Keyboard Shortcuts
│   ├── panel.py                # Side Stats Panel & Solved Banner
│   └── renderer.py             # Map Edge & Polygon Canvas Renderer
├── utils/                      # Helper Utilities
│   ├── helpers.py              # Math Clamping & Helpers
│   └── timer.py                # Stopwatch Timer Utility
├── backend/                    # FastAPI REST Server & Database Layer
│   ├── alembic/                # Database Migrations
│   ├── alembic.ini             # Migration Config
│   └── app/
│       ├── main.py             # FastAPI App Entry & OpenAPI Setup
│       ├── api/                # REST Routers (/health, /generate-map, /solve, /hint, /validate, /leaderboard, /statistics)
│       ├── core/               # DB Connection Engine, Pooling & Settings
│       ├── models/             # SQLAlchemy ORM Entities (Users, Maps, Games, Leaderboard, Statistics)
│       ├── repositories/       # Data Access Repository Layer (BaseRepository, MapRepository, GameRepository, etc.)
│       ├── schemas/            # Pydantic Input/Output Schemas
│       └── services/           # Business Logic & Service Layers
└── frontend/                   # Modern Vanilla Web Client (SPA)
    ├── index.html              # HTML5 Layout & Navigation
    ├── css/                    # Glassmorphism & Responsive Design System
    └── js/                     # ES Modules (api.js, camera.js, renderer.js, events.js, ui.js, main.js)
```

---

## ⚡ Quick Start Guide

### 1. Prerequisites
- Python 3.10+
- PostgreSQL (Optional; falls back to SQLite automatically for local development)

### 2. Environment Setup
```bash
# Install dependencies
pip install -r requirements.txt
```

### 3. Launch Option A: Native Desktop App (Pygame)
```bash
python main.py
```

### 4. Launch Option B: Full-Stack Web Platform (FastAPI + Web Client)

#### Start FastAPI REST Backend:
```bash
uvicorn backend.app.main:app --reload --port 8000
```
- **API Docs (Swagger UI)**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc)

#### Serve Web Frontend:
```bash
python -m http.server 3000 --directory frontend
```
Open **`http://localhost:3000`** in any web browser!

---

## 🎹 Desktop Keyboard & Mouse Shortcuts

| Key / Mouse Action | Action |
| :--- | :--- |
| **1 - 4** | Select active color (Red, Green, Blue, Yellow) |
| **Left Click** | Color target region under cursor |
| **Right Drag** | Pan viewport |
| **Mouse Wheel** | Zoom in / out centered on cursor |
| **SPACE** | Run AI Backtracking Solver |
| **H** | Switch to Human Mode |
| **A** | Switch to AI Mode |
| **5** | Set Easy difficulty (20 Points) |
| **6** | Set Medium difficulty (50 Points) |
| **7** | Set Hard difficulty (80 Points) |
| **R** | Reset current map coloring |
| **N** | Generate new random map |

---

## 🌐 REST API Endpoints Overview

| HTTP Method | Route | Description |
| :--- | :--- | :--- |
| `GET` | `/health` | Health check endpoint |
| `POST` | `/generate-map` | Generates Voronoi map data, region graph, and degree difficulty |
| `POST` | `/solve` | Executes MRV + Backtracking solver and returns complete solution |
| `POST` | `/hint` | Returns next recommended move selected by MRV heuristic |
| `POST` | `/validate` | Validates if a color move satisfies neighbor constraints |
| `GET` | `/leaderboard` | Returns top high score entries |
| `GET` | `/statistics` | Returns platform summary metrics |
