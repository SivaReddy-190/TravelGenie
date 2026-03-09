import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from groq import Groq
from app.config import GROQ_API_KEY
from ai.prompt_templates import CHAT_SYSTEM_PROMPT


def chat_with_genie(messages: list) -> str:
    """Send a chat conversation to Groq and get a response."""
    if not GROQ_API_KEY:
        return "⚠️ Groq API key missing. Please check your .env file."
    
    client = Groq(api_key=GROQ_API_KEY)
    full_messages = [{"role": "system", "content": CHAT_SYSTEM_PROMPT}] + messages

    try:
        completion = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=full_messages,
            temperature=0.7,
            max_tokens=2048,
        )
        return completion.choices[0].message.content
    except Exception as e:
        return f"⚠️ Error: {e}"
