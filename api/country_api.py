import requests


def get_country_info(country_name: str) -> dict:
    """Get info about a country from REST Countries API (no key required)."""
    try:
        url = f"https://restcountries.com/v3.1/name/{country_name}"
        resp = requests.get(url, timeout=10)
        if resp.status_code == 200:
            data = resp.json()[0]
            currencies = data.get("currencies", {})
            currency_info = list(currencies.values())[0] if currencies else {}
            languages = data.get("languages", {})
            return {
                "name": data.get("name", {}).get("common", country_name),
                "capital": data.get("capital", ["N/A"])[0],
                "region": data.get("region", ""),
                "population": data.get("population", 0),
                "currency_name": currency_info.get("name", ""),
                "currency_symbol": currency_info.get("symbol", ""),
                "languages": list(languages.values()),
                "flag": data.get("flags", {}).get("png", ""),
                "timezone": data.get("timezones", [""])[0],
            }
    except:
        pass
    return {}
