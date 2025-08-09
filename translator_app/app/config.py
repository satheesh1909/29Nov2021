import os
from dotenv import load_dotenv

# Load .env if present
load_dotenv()

LT_API_URL = os.getenv("LT_API_URL", "https://libretranslate.com")

REQUEST_TIMEOUT_SECONDS = float(os.getenv("REQUEST_TIMEOUT_SECONDS", "15"))