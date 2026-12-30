"""GitHub public read tools with authentication and rate-limit-aware errors."""
import os
import requests
from langchain_core.tools import tool
from .http_errors import describe_request_error
API_BASE = "https://api.github.com"

def _headers() -> dict:
    headers = {"Accept":"application/vnd.github+json", "X-GitHub-Api-Version":"2022-11-28"}
    token = os.getenv("GITHUB_TOKEN")
    if token: headers["Authorization"] = f"Bearer {token}"
    return headers

def _get(url: str, *, params=None):
    response = requests.get(url, headers=_headers(), params=params, timeout=20)
    response.raise_for_status()
    return response

@tool
def search_github_repositories(query: str) -> str:
    """Search public GitHub repositories.

    Args:
        query: GitHub repository search query, e.g. langchain azure agents.
    """
    if not isinstance(query, str) or not query.strip(): return "GitHub search query cannot be empty."
    try:
        data = _get(f"{API_BASE}/search/repositories", params={"q":query.strip(),"sort":"stars","order":"desc","per_page":5}).json()
        items = data.get("items", [])
        if not items: return f"No public repositories found for: {query}"
        return "\n".join(f"{i}. {x.get('full_name','Unknown')} (⭐ {x.get('stargazers_count',0)})\n   {x.get('description') or 'No description'}\n   {x.get('html_url','')}" for i,x in enumerate(items,1))
    except requests.exceptions.RequestException as exc:
        return describe_request_error("GitHub repository search", exc)
    except ValueError:
        return "GitHub returned an invalid JSON response."

@tool
def get_github_repository_issues(owner: str, repo: str, state: str = "open") -> str:
    """List public repository issues (pull requests excluded).

    Args:
        owner: Repository owner or organization.
        repo: Repository name.
        state: Issue state: open, closed, or all.
    """
    if not owner or not owner.strip() or not repo or not repo.strip(): return "Repository owner and name are required."
    if state not in {"open","closed","all"}: return "Invalid state. Use open, closed, or all."
    try:
        data = _get(f"{API_BASE}/repos/{owner.strip()}/{repo.strip()}/issues", params={"state":state,"per_page":10}).json()
        issues = [x for x in data if isinstance(x,dict) and "pull_request" not in x]
        if not issues: return f"No {state} issues found for {owner}/{repo}."
        return "\n".join(f"#{x.get('number')} [{x.get('state')}] {x.get('title')}\n{x.get('html_url','')}" for x in issues)
    except requests.exceptions.RequestException as exc:
        return describe_request_error("GitHub issues lookup", exc)
    except ValueError:
        return "GitHub returned an invalid JSON response."
