"""Central application configuration.

Keeping paths and constants in one place makes the project easier to move,
test, and deploy. Every module imports from here instead of hard-coding paths.
"""

from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"
DATABASE_DIR = BASE_DIR / "database"
MODELS_DIR = BASE_DIR / "models"
EXPORTS_DIR = BASE_DIR / "exports"
ASSETS_DIR = BASE_DIR / "assets"

DATASET_PATH = DATA_DIR / "movies.csv"
DATABASE_PATH = DATABASE_DIR / "recommendation_platform.db"
MODEL_CACHE_PATH = MODELS_DIR / "recommendation_cache.pkl"
STYLE_PATH = ASSETS_DIR / "style.css"

APP_NAME = "AI-Powered Recommendation System"
DEFAULT_TOP_N = 10
RANDOM_STATE = 42

SUPPORTED_VECTOR_TYPES = ("tfidf", "count")


def ensure_project_directories() -> None:
    """Create runtime directories if the project is freshly cloned."""
    for directory in (DATA_DIR, DATABASE_DIR, MODELS_DIR, EXPORTS_DIR, ASSETS_DIR):
        directory.mkdir(parents=True, exist_ok=True)
