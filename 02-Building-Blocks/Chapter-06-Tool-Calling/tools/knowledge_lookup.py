"""Tiny in-memory knowledge lookup tool for the chapter."""
from langchain_core.tools import tool

_KNOWLEDGE_BASE = {
    "tool calling": (
        "Tool calling lets a model request that an application execute a named "
        "function with structured arguments. The application executes the function "
        "and returns its result to the model."
    ),
    "langchain": (
        "LangChain is a framework for composing applications around language models, "
        "prompts, tools, retrievers, and other components."
    ),
    "agent": (
        "An agent typically combines a model, tools, and a control loop that can "
        "select actions based on observations and continue toward a goal."
    ),
    "gemini": (
        "Gemini is Google's family of generative AI models. In this chapter, Gemini "
        "is the model that can request the application's registered tools."
    ),
}


@tool
def search_knowledge(query: str) -> str:
    """Search the chapter's small local sample knowledge base.

    Args:
        query: A short topic or phrase, such as 'tool calling' or 'agent'.
    """
    normalized = query.strip().lower()
    matches = [
        (topic, content)
        for topic, content in _KNOWLEDGE_BASE.items()
        if topic in normalized or normalized in topic
    ]
    if not matches:
        # Lightweight keyword matching for broader questions.
        matches = [
            (topic, content)
            for topic, content in _KNOWLEDGE_BASE.items()
            if any(word in content.lower() for word in normalized.split() if len(word) > 3)
        ]
    if not matches:
        return "No matching entry found in the local sample knowledge base."
    return "\n".join(f"{topic}: {content}" for topic, content in matches)
