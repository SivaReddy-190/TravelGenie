import requests


def geocode(place_name: str) -> dict:
    """Get lat/lon for a place name using Nominatim (free, no key)."""
    try:
        url = "https://nominatim.openstreetmap.org/search"
        params = {"q": place_name, "format": "json", "limit": 1}
        headers = {"User-Agent": "TravelGenieAI/1.0"}
        resp = requests.get(url, params=params, headers=headers, timeout=10)
        if resp.status_code == 200 and resp.json():
            data = resp.json()[0]
            return {
                "lat": float(data["lat"]),
                "lon": float(data["lon"]),
                "display_name": data.get("display_name", place_name),
            }
    except:
        pass
    return {"lat": 0.0, "lon": 0.0, "display_name": place_name}
