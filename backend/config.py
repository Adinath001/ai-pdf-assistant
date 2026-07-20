from pathlib import Path
from dotenv import load_dotenv
import os

BASE_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = BASE_DIR / ".env"

print("Looking for .env at:", ENV_FILE)
print("Exists:", ENV_FILE.exists())

load_dotenv(ENV_FILE)

GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

print("API Key Loaded:", GOOGLE_API_KEY is not None)

if not GOOGLE_API_KEY:
    raise ValueError("GOOGLE_API_KEY not found in .env file")