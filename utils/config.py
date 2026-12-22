import os

from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL")
BEYOND_PRESENCE_API_KEY = os.getenv("BEYOND_PRESENCE_API_KEY")
BEYOND_PRESENCE_AGENT_ID = os.getenv("BEYOND_PRESENCE_AGENT_ID")
BEYOND_PRESENCE_AVATAR_ID = os.getenv(
    "BEYOND_PRESENCE_AVATAR_ID",
    "1c8f60a9-007f-48df-bc71-6adb7b8c629c",
)


def validate_groq_config() -> None:
    if not GROQ_API_KEY:
        raise RuntimeError("GROQ_API_KEY is missing from .env.")
    if not GROQ_MODEL:
        raise RuntimeError("GROQ_MODEL is missing from .env.")
