from .calculator import calculate
from .weather import get_weather
from .knowledge_lookup import search_knowledge
from .serp_search import search_google
from .live_weather import get_live_weather
from .wikipedia import search_wikipedia, get_wikipedia_summary
from .github import search_github_repositories, get_github_repository_issues

BASE_TOOLS = [calculate, get_weather, search_knowledge]
EXTERNAL_TOOLS = [search_google, get_live_weather, search_wikipedia,
                  get_wikipedia_summary, search_github_repositories,
                  get_github_repository_issues]
ALL_TOOLS = BASE_TOOLS + EXTERNAL_TOOLS
TOOLS = ALL_TOOLS
