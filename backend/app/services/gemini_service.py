from app.config import settings


def ask_gemini(prompt: str, system: str = "") -> str | None:
    """Return an AI response when configured; None lets the tutor use its offline fallback."""
    if not settings.gemini_api_key:
        return None
    try:
        import google.generativeai as genai
        genai.configure(api_key=settings.gemini_api_key)
        model = genai.GenerativeModel(settings.gemini_model, system_instruction=system or None)
        return model.generate_content(prompt).text
    except Exception:
        return None
