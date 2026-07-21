import json

from google import genai
from google.genai import types

from .config import Settings
from .prompts import SYSTEM_PROMPT


class AIError(RuntimeError):
    """Raised when Gemini cannot answer the question."""
    pass


async def answer_question(settings: Settings, question: str, context: dict) -> str:
    """
    Sends the user's question and Monday.com context to Gemini
    and returns the generated answer.
    """

    # Only check if the key exists
    if not settings.gemini_api_key:
        raise AIError("GEMINI_API_KEY is missing. Please update backend/.env.")

    try:
        print("=" * 60)
        print("Gemini Model :", settings.gemini_model)
        print("API Key      :", settings.gemini_api_key[:10] + "********")
        print("=" * 60)

        client = genai.Client(api_key=settings.gemini_api_key)

        prompt = f"""
You are an AI Business Analyst.

Answer ONLY using the provided Monday.com data.

Question:
{question}

Monday.com Data:
{json.dumps(context, indent=2, default=str)}
"""

        response = client.models.generate_content(
            model=settings.gemini_model,
            contents=prompt,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                temperature=0.2,
                max_output_tokens=1024,
            ),
        )

        if response is None:
            raise AIError("Gemini returned no response.")

        if not getattr(response, "text", None):
            raise AIError(f"Gemini returned an empty response.\n\n{response}")

        return response.text.strip()

    except Exception as exc:
        print("\n========== GEMINI ERROR ==========")
        print(type(exc).__name__)
        print(exc)
        print("==================================\n")

        raise AIError(str(exc)) from exc