"""SerpApi-backed Google web search tool."""
import os
import requests
from langchain_core.tools import tool
from .http_errors import describe_request_error
SERPAPI_URL = "https://serpapi.com/search.json"

@tool
def search_google(query: str, num_results: int = 5) -> str:
    """Search Google web results through SerpApi.

    Args:
        query: Search query.
        num_results: Number of results to return (1-10).
    """
    api_key = os.getenv("SERP_API_KEY") or os.getenv("SERPAPI_API_KEY")
    if not api_key:
        return "SerpApi is not configured. Set SERP_API_KEY (or SERPAPI_API_KEY) in .env."
    if not isinstance(query, str) or not query.strip():
        return "Search query cannot be empty."
    try:
        count = max(1, min(int(num_results), 10))
        response = requests.get(SERPAPI_URL, params={"engine":"google", "q":query.strip(),
            "api_key":api_key, "num":count, "gl":"in", "hl":"en"}, timeout=20)
        response.raise_for_status()
        data = response.json()
        if data.get("error"):
            return f"SerpApi returned an error: {data['error']}"
        results = data.get("organic_results", [])[:count]
        if not results:
            return f"No organic search results found for: {query}"
        return "\n".join(f"{item.get('position','?')}. {item.get('title','Untitled')}\n   {item.get('snippet','No snippet available')}\n   URL: {item.get('link','Unavailable')}" for item in results)
    except (ValueError, TypeError) as exc:
        return f"Invalid SerpApi argument: {exc}"
    except requests.exceptions.RequestException as exc:
        return describe_request_error("SerpApi", exc)
    except ValueError:
        return "SerpApi returned an invalid JSON response."
