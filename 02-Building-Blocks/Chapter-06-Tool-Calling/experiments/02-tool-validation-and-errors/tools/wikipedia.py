
"""Wikipedia search and article summary tools."""

import requests
from urllib.parse import quote

from langchain_core.tools import tool


# New MediaWiki REST API: search
SEARCH_BASE_URL = "https://en.wikipedia.org/w/rest.php/v1"

# Wikimedia REST API: article summaries
SUMMARY_BASE_URL = "https://en.wikipedia.org/api/rest_v1"

HEADERS = {
    "User-Agent": (
        "building-ai-systems-learning-project/1.0 "
        "(educational use)"
    )
}

REQUEST_TIMEOUT = 15


@tool
def search_wikipedia(query: str) -> str:
    """Search English Wikipedia and return matching article titles and descriptions.

    Args:
        query: Topic or phrase to search for.
    """

    if not query or not query.strip():
        return "Please provide a Wikipedia search query."

    try:
        response = requests.get(
            f"{SEARCH_BASE_URL}/search/page",
            headers=HEADERS,
            params={
                "q": query,
                "limit": 5,
            },
            timeout=REQUEST_TIMEOUT,
        )

        response.raise_for_status()

        pages = response.json().get("pages", [])

        if not pages:
            return f"No Wikipedia pages found for: {query}"

        results = []

        for index, page in enumerate(pages, start=1):
            title = page.get("title", "Unknown title")
            key = page.get("key", title.replace(" ", "_"))

            article_url = (
                "https://en.wikipedia.org/wiki/"
                + quote(key, safe="()_:")
            )

            results.append(
                f"{index}. {title} — "
                f"{page.get('description', 'No description')}\n"
                f"   URL: {article_url}"
            )

        return "\n".join(results)

    except requests.exceptions.Timeout:
        return "Wikipedia search timed out."

    except requests.exceptions.RequestException as exc:
        return f"Wikipedia search failed: {exc}"

    except ValueError:
        return "Wikipedia returned an invalid search response."


@tool
def get_wikipedia_summary(title: str) -> str:
    """Retrieve the introductory summary of an English Wikipedia article.

    Args:
        title: Exact or approximate Wikipedia article title.
    """

    if not title or not title.strip():
        return "Please provide a Wikipedia article title."

    normalized_title = title.strip().replace(" ", "_")

    encoded_title = quote(normalized_title, safe="()_:")

    url = f"{SUMMARY_BASE_URL}/page/summary/{encoded_title}"

    try:
        response = requests.get(
            url,
            headers=HEADERS,
            timeout=REQUEST_TIMEOUT,
        )

        if response.status_code == 404:
            return (
                f"Wikipedia article not found: {title}. "
                "Use the exact article title returned by search_wikipedia."
            )

        response.raise_for_status()

        data = response.json()

        extract = data.get("extract")

        if not extract:
            return f"No introductory summary available for: {title}"

        article_title = data.get("title", title)

        source_url = (
            data.get("content_urls", {})
            .get("desktop", {})
            .get("page", "https://en.wikipedia.org")
        )

        return (
            f"{article_title}\n\n"
            f"{extract}\n\n"
            f"Source: {source_url}"
        )

    except requests.exceptions.Timeout:
        return f"Wikipedia summary request timed out for: {title}"

    except requests.exceptions.RequestException as exc:
        return f"Wikipedia summary retrieval failed: {exc}"

    except ValueError:
        return "Wikipedia returned an invalid summary response."
