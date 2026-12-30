"""Live weather tool using Open-Meteo geocoding and forecast APIs."""
import requests
from langchain_core.tools import tool
from .http_errors import describe_request_error
GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"

@tool
def get_live_weather(city: str) -> str:
    """Get current weather conditions using Open-Meteo.

    Args:
        city: City/town name; add district or country to disambiguate small places.
    """
    if not isinstance(city, str) or not city.strip():
        return "City cannot be empty."
    try:
        geo = requests.get(GEOCODING_URL, params={"name":city.strip(), "count":5,
            "language":"en", "format":"json"}, timeout=15)
        geo.raise_for_status()
        locations = geo.json().get("results", [])
        if not locations:
            return (f"I couldn't resolve '{city}' in Open-Meteo geocoding. "
                    "Try the nearest well-known town/city plus district and country; do not guess coordinates.")
        if len(locations) > 1:
            choices = [f"{p.get('name')}, {p.get('admin1','')}, {p.get('country','')}" for p in locations[:5]]
            exact = [p for p in locations if p.get('name','').casefold() == city.strip().casefold()]
            if not exact:
                return "The place name is ambiguous. Please specify one of: " + "; ".join(choices)
            place = exact[0]
        else:
            place = locations[0]
        forecast = requests.get(FORECAST_URL, params={"latitude":place["latitude"],
            "longitude":place["longitude"], "current":"temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m",
            "timezone":"auto"}, timeout=15)
        forecast.raise_for_status()
        data = forecast.json(); current = data.get("current", {})
        return (f"Live weather from Open-Meteo for {place.get('name',city)}, "
            f"{place.get('admin1','')}, {place.get('country','')}: {current.get('temperature_2m')}°C; "
            f"feels like {current.get('apparent_temperature')}°C; humidity {current.get('relative_humidity_2m')}%; "
            f"wind {current.get('wind_speed_10m')} km/h; precipitation {current.get('precipitation')} mm; "
            f"weather code {current.get('weather_code')}; observation time {current.get('time')} ({data.get('timezone','local time')}).")
    except requests.exceptions.RequestException as exc:
        return describe_request_error("Open-Meteo", exc)
    except (ValueError, KeyError, TypeError):
        return "Open-Meteo returned an unexpected response. Verify the place name and try again later."
