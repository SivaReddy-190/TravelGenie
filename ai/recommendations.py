import json
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from groq import Groq
from app.config import GROQ_API_KEY
from ai.prompt_templates import build_recommendation_prompt
from ai.itinerary_generator import parse_json_response


def get_smart_recommendations(interests: str) -> list:
    """Get AI-powered destination recommendations based on interests."""
    if not GROQ_API_KEY:
        return []

    client = Groq(api_key=GROQ_API_KEY)
    prompt = build_recommendation_prompt(interests)

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a travel recommendation expert. Output only valid JSON."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.8,
            max_tokens=2048,
        )
        raw = completion.choices[0].message.content
        parsed = parse_json_response(raw)
        return parsed if isinstance(parsed, list) else []
    except:
        return []
