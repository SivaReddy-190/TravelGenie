import requests
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app.config import UNSPLASH_ACCESS_KEY

FALLBACK_IMAGE = "https://images.unsplash.com/photo-1436491865332-7a61a109cc05?q=80&w=2074&auto=format&fit=crop"


def get_destination_photos(query: str, count: int = 5) -> list:
    """Get travel photos from Unsplash."""
    if not UNSPLASH_ACCESS_KEY:
        return [FALLBACK_IMAGE]
    try:
        url = "https://api.unsplash.com/search/photos"
        params = {
            "query": f"{query} travel",
            "client_id": UNSPLASH_ACCESS_KEY,
            "per_page": count,
            "orientation": "landscape",
        }
        resp = requests.get(url, params=params, timeout=10)
        if resp.status_code == 200:
            results = resp.json().get("results", [])
            return [r["urls"]["regular"] for r in results] if results else [FALLBACK_IMAGE]
    except:
        pass
    return [FALLBACK_IMAGE]
