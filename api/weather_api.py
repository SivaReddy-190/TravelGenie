import requests
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app.config import OPENWEATHERMAP_API_KEY


def get_current_weather(city: str) -> dict:
    """Fetch current weather for a city from OpenWeatherMap."""
    if not OPENWEATHERMAP_API_KEY:
        return {"error": "OpenWeatherMap API key missing"}
    try:
        url = "http://api.openweathermap.org/data/2.5/weather"
        params = {"q": city, "appid": OPENWEATHERMAP_API_KEY, "units": "metric"}
        resp = requests.get(url, params=params, timeout=10)
        if resp.status_code == 200:
            data = resp.json()
            return {
                "city": data.get("name", city),
                "temp": data["main"]["temp"],
                "feels_like": data["main"]["feels_like"],
                "humidity": data["main"]["humidity"],
                "description": data["weather"][0]["description"].title(),
                "icon": data["weather"][0]["icon"],
                "wind_speed": data["wind"]["speed"],
            }
        return {"error": f"Weather API returned {resp.status_code}"}
    except Exception as e:
        return {"error": str(e)}


def get_forecast(city: str) -> list:
    """Fetch 5-day / 3-hour forecast."""
    if not OPENWEATHERMAP_API_KEY:
        return []
    try:
        url = "http://api.openweathermap.org/data/2.5/forecast"
        params = {"q": city, "appid": OPENWEATHERMAP_API_KEY, "units": "metric", "cnt": 40}
        resp = requests.get(url, params=params, timeout=10)
        if resp.status_code == 200:
            items = resp.json().get("list", [])
            forecasts = []
            for item in items:
                forecasts.append({
                    "dt_txt": item["dt_txt"],
                    "temp": item["main"]["temp"],
                    "description": item["weather"][0]["description"].title(),
                    "icon": item["weather"][0]["icon"],
                })
            return forecasts
    except:
        pass
    return []
