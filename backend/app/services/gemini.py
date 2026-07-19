from google import genai

from app.core.config import get_settings


def get_gemini_client() -> genai.Client:
    """Create a Gemini client only when an AI feature needs one."""
    settings = get_settings()
    if not settings.gemini_api_key:
        raise RuntimeError("GLOSS_GEMINI_API_KEY is not configured.")
    return genai.Client(api_key=settings.gemini_api_key)
