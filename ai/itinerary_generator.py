import json
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from groq import Groq
from app.config import GROQ_API_KEY
from ai.prompt_templates import SYSTEM_PROMPT, build_user_prompt


def parse_json_response(text: str) -> dict | None:
    """Extract JSON from a markdown code block or raw text."""
    try:
        if "```json" in text:
            json_str = text.split("```json")[1].split("```")[0].strip()
            return json.loads(json_str)
        elif "```" in text:
            json_str = text.split("```")[1].split("```")[0].strip()
            return json.loads(json_str)
        else:
            return json.loads(text)
    except:
        return None


def generate_itinerary(
    destination: str,
    days: int,
    budget: float,
    preferences: str = "",
    weather_info: str = "",
    travel_style: str = "General",
) -> dict:
    """Generate a travel itinerary using Groq LLM."""
    if not GROQ_API_KEY:
        return {"error": "Groq API key is missing. Please check your .env file."}

    client = Groq(api_key=GROQ_API_KEY)
    user_prompt = build_user_prompt(destination, days, budget, preferences, weather_info, travel_style)

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            temperature=0.7,
            max_tokens=4096,
        )
        raw = completion.choices[0].message.content
        parsed = parse_json_response(raw)
        return {"parsed": parsed, "raw": raw}
    except Exception as e:
        return {"error": str(e)}
