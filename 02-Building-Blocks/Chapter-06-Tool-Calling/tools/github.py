"""GitHub public read tools using GitHub REST API."""
import os
import requests
from langchain_core.tools import tool

API_BASE = "https://api.github.com"


def _headers() -> dict:
    headers = {"Accept": "application/vnd.github+json", "X-GitHub-Api-Version": "2022-11-28"}
    token = os.getenv("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


@tool
def search_github_repositories(query: str) -> str:
    """Search public GitHub repositories and return names, descriptions, and URLs.

    Args:
        query: GitHub repository search query, such as langchain azure agents.
    """
    response = requests.get(
        f"{API_BASE}/search/repositories",
        headers=_headers(),
        params={"q": query, "sort": "stars", "order": "desc", "per_page": 5},
        timeout=20,
    )
    response.raise_for_status()
    items = response.json().get("items", [])
    if not items:
        return f"No public repositories found for: {query}"
    return "\n".join(
        f"{index}. {item['full_name']} (⭐ {item.get('stargazers_count', 0)})\n"
        f"   {item.get('description') or 'No description'}\n"
        f"   {item['html_url']}"
        for index, item in enumerate(items, start=1)
    )


@tool
def get_github_repository_issues(owner: str, repo: str, state: str = "open") -> str:
    """List issues for a public GitHub repository. Pull requests are excluded.

    Args:
        owner: Repository owner or organization.
        repo: Repository name.
        state: Issue state: open, closed, or all.
    """
    if state not in {"open", "closed", "all"}:
        return "Invalid state. Use open, closed, or all."
    response = requests.get(
        f"{API_BASE}/repos/{owner}/{repo}/issues",
        headers=_headers(),
        params={"state": state, "per_page": 10},
        timeout=20,
    )
    response.raise_for_status()
    issues = [item for item in response.json() if "pull_request" not in item]
    if not issues:
        return f"No {state} issues found for {owner}/{repo}."
    return "\n".join(
        f"#{item['number']} [{item['state']}] {item['title']}\n{item['html_url']}"
        for item in issues
    )
