"""Live weather tool using Open-Meteo geocoding and forecast APIs."""
import requests
from langchain_core.tools import tool

GEOCODING_URL = "https://geocoding-api.open-meteo.com/v1/search"
FORECAST_URL = "https://api.open-meteo.com/v1/forecast"


@tool
def get_live_weather(city: str) -> str:
    """Get current weather conditions for a city using Open-Meteo.

    Args:
        city: City name, for example Hyderabad, India.
    """
    if not city.strip():
        return "City cannot be empty."

    geo_response = requests.get(
        GEOCODING_URL,
        params={"name": city, "count": 1, "language": "en", "format": "json"},
        timeout=15,
    )
    geo_response.raise_for_status()
    locations = geo_response.json().get("results", [])
    if not locations:
        return f"I couldn't find a location matching {city}."

    place = locations[0]
    forecast_response = requests.get(
        FORECAST_URL,
        params={
            "latitude": place["latitude"],
            "longitude": place["longitude"],
            "current": "temperature_2m,relative_humidity_2m,apparent_temperature,is_day,precipitation,weather_code,wind_speed_10m",
            "timezone": "auto",
        },
        timeout=15,
    )
    forecast_response.raise_for_status()
    forecast_data = forecast_response.json()
    current = forecast_data.get("current", {})
    return (
        f"Live weather from Open-Meteo for {place.get('name', city)}, "
        f"{place.get('country', '')}: {current.get('temperature_2m')}°C; "
        f"feels like {current.get('apparent_temperature')}°C; "
        f"humidity {current.get('relative_humidity_2m')}%; "
        f"wind {current.get('wind_speed_10m')} km/h; "
        f"precipitation {current.get('precipitation')} mm; "
        f"weather code {current.get('weather_code')}; "
        f"observation time {current.get('time')} ({forecast_data.get('timezone', 'local time')})."
    )
