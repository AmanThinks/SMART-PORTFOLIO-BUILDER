import os
from pathlib import Path

from dotenv import load_dotenv


BASE_DIR = Path(__file__).resolve().parent
ENV_FILE = BASE_DIR / ".env"

load_dotenv(ENV_FILE)

DATABASE_URL = os.getenv("DATABASE_URL")
XAI_API_KEY = os.getenv("XAI_API_KEY")
XAI_BASE_URL = os.getenv("XAI_BASE_URL", "https://api.x.ai/v1")
GROK_MODEL = os.getenv("GROK_MODEL", "grok-4.20-reasoning")

UPLOADS_DIR = BASE_DIR / "uploads"
PROFILE_PHOTOS_DIR = UPLOADS_DIR / "profile_photos"
GENERATED_PORTFOLIOS_DIR = BASE_DIR / "generated_portfolios"


def ensure_runtime_dirs():
    for directory in (UPLOADS_DIR, PROFILE_PHOTOS_DIR, GENERATED_PORTFOLIOS_DIR):
        directory.mkdir(parents=True, exist_ok=True)
