
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

# Read Gemini API key
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")

# Read Gemini model name
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-2.5-flash"
)
