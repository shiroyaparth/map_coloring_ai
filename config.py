"""Central configuration for the AI Map Coloring project.

All constants (window dimensions, colors, difficulty presets, UI layout,
and algorithm parameters) live here to avoid magic numbers in game logic.
"""

# ---------------------------------------------------------------------------
# Window / Display
# ---------------------------------------------------------------------------
WIDTH = 1200
HEIGHT = 750
FPS = 60
WINDOW_TITLE = "AI Map Coloring"

FONT_SIZE = 24
BIG_FONT_SIZE = 40

# ---------------------------------------------------------------------------
# Map Generation & Difficulty Presets
# ---------------------------------------------------------------------------
DEFAULT_POINTS = 50

EASY_POINTS = 20
MEDIUM_POINTS = 50
HARD_POINTS = 80

# Bounding box coordinates for scattering random seed points
MAP_MARGIN_X = (50, 900)
MAP_MARGIN_Y = (50, 650)

# ---------------------------------------------------------------------------
# Palette & Coloring Rules
# ---------------------------------------------------------------------------
NUM_COLORS = 4

COLORS = [
    (255, 0, 0),    # 0: Red
    (0, 200, 0),    # 1: Green
    (0, 120, 255),  # 2: Blue
    (255, 200, 0),  # 3: Yellow
]

COLOR_NAMES = ["Red", "Green", "Blue", "Yellow"]

# Sentinel value larger than max options (NUM_COLORS) for MRV heuristic selection
MRV_SENTINEL = 10

# ---------------------------------------------------------------------------
# Camera (Zoom & Pan)
# ---------------------------------------------------------------------------
ZOOM_MIN = 0.5
ZOOM_MAX = 3.0
ZOOM_STEP = 0.1

# ---------------------------------------------------------------------------
# AI Solver
# ---------------------------------------------------------------------------
AI_STEP_DELAY_MS = 10

# ---------------------------------------------------------------------------
# Visual Styles
# ---------------------------------------------------------------------------
BACKGROUND_COLOR = (240, 240, 240)
EDGE_COLOR = (180, 180, 180)
REGION_BORDER_COLOR = (0, 0, 0)
HIGHLIGHT_COLOR = (255, 0, 255)

# Grayscale shading for uncolored regions based on neighbor degree
SHADE_MAX = 240
SHADE_MIN = 180
SHADE_PER_NEIGHBOR = 10

# ---------------------------------------------------------------------------
# UI Panel Layout
# ---------------------------------------------------------------------------
UI_BG_COLOR = (30, 30, 30)
UI_TEXT_COLOR = (255, 255, 255)
SOLVED_BG_COLOR = (20, 120, 20)

UI_PANEL_X = 950
UI_PANEL_WIDTH = 250

UI_TITLE_POS = (1020, 20)
UI_TEXT_START_Y = 100
UI_TEXT_X = 970
UI_LINE_HEIGHT = 25

SOLVED_BOX = (970, 680, 210, 50)
SOLVED_TEXT_CENTER = (1075, 705)
