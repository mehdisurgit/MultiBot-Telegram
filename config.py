import os
from pathlib import Path
from dotenv import load_dotenv

ENV_PATH = Path(__file__).resolve().parent / ".env"
load_dotenv(ENV_PATH, override=True)

TOKEN = os.getenv("TELEGRAM_TOKEN")

if not TOKEN:
    raise RuntimeError(f"Variable TOKEN introuvable dans {ENV_PATH}")

VERSIONS = "1.0.0"
AUTHOR = "sayohelloworld"
BOT_NAME = "MultiBot"