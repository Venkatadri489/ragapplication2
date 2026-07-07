import os
from pathlib import Path

from dotenv import load_dotenv

load_dotenv(dotenv_path=Path(__file__).resolve().parents[1] / ".env")


def _get_model():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise RuntimeError("GEMINI_API_KEY is not set")

    try:
        from google import genai as google_genai

        return google_genai.Client(api_key=api_key)
    except Exception:
        import google.generativeai as genai

        genai.configure(api_key=api_key)
        return genai.GenerativeModel("gemini-1.5-flash")


def ask_llm(prompt):
    model = _get_model()
    try:
        if hasattr(model, "models"):
            response = model.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt,
            )
            return getattr(response, "text", str(response))

        response = model.generate_content(prompt)
        return getattr(response, "text", str(response))
    except Exception as exc:
        raise RuntimeError(f"Gemini request failed: {exc}") from exc
