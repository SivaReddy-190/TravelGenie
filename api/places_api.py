import requests
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app.config import FOURSQUARE_API_KEY


def search_places(query: str, lat: float, lon: float, limit: int = 10) -> list:
    """Search for places near coordinates using Foursquare Places API."""
    if not FOURSQUARE_API_KEY:
        return []
    try:
        url = "https://api.foursquare.com/v3/places/search"
        headers = {
            "Authorization": FOURSQUARE_API_KEY,
            "Accept": "application/json",
        }
        params = {
            "query": query,
            "ll": f"{lat},{lon}",
            "limit": limit,
        }
        resp = requests.get(url, headers=headers, params=params, timeout=10)
        if resp.status_code == 200:
            results = resp.json().get("results", [])
            places = []
            for place in results:
                loc = place.get("location", {})
                places.append({
                    "name": place.get("name", ""),
                    "address": loc.get("formatted_address", loc.get("address", "")),
                    "lat": place.get("geocodes", {}).get("main", {}).get("latitude"),
                    "lon": place.get("geocodes", {}).get("main", {}).get("longitude"),
                    "category": place.get("categories", [{}])[0].get("name", "") if place.get("categories") else "",
                })
            return places
    except:
        pass
    return []


def get_nearby_attractions(lat: float, lon: float, limit: int = 15) -> list:
    """Get popular attractions near a location."""
    return search_places("attractions tourist", lat, lon, limit)


def get_nearby_restaurants(lat: float, lon: float, limit: int = 10) -> list:
    """Get local restaurants near a location."""
    return search_places("local restaurant food", lat, lon, limit)
