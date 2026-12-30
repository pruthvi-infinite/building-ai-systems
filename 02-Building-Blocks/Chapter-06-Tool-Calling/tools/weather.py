"""Mock weather tool backed by local sample data."""
from langchain_core.tools import tool

_SAMPLE_WEATHER = {
    "hyderabad": {"condition": "Partly cloudy", "temperature_c": 29},
    "mumbai": {"condition": "Humid with clouds", "temperature_c": 30},
    "delhi": {"condition": "Hazy", "temperature_c": 24},
    "bengaluru": {"condition": "Light rain", "temperature_c": 22},
}


@tool
def get_weather(city: str) -> str:
    """Look up illustrative MOCK weather data for a supported city.

    This tool does not access a live weather service.

    Args:
        city: City name, for example Hyderabad, Mumbai, Delhi, or Bengaluru.
    """
    key = city.strip().lower()
    data = _SAMPLE_WEATHER.get(key)
    if not data:
        available = ", ".join(city.title() for city in _SAMPLE_WEATHER)
        return f"No sample weather data for {city}. Supported cities: {available}."
    return (
        f"MOCK SAMPLE DATA (not live weather) for {city.title()}: "
        f"{data['condition']}, {data['temperature_c']}°C."
    )
