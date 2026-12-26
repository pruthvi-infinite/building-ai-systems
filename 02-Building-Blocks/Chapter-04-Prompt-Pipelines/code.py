"""Chapter 04: Prompt pipelines with LangChain and a local Ollama model."""

import os
import sys

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_ollama import ChatOllama


def build_chain():
    """Create a prompt -> local chat model -> string parser pipeline."""
    load_dotenv()
    model_name = os.getenv("OLLAMA_MODEL")
    base_url = os.getenv("OLLAMA_BASE_URL")

    prompt = ChatPromptTemplate.from_messages([
        ("system", "You are a clear, accurate, and practical technical educator. "
                   "Explain concepts at the requested level. If uncertain, say so."),
        ("human", "Explain {topic} for {audience}. Use a {style} style. "
                  "Include a short example where useful."),
    ])
    llm = ChatOllama(model=model_name, base_url=base_url, temperature=0.3)
    return prompt | llm | StrOutputParser()


def main():
    load_dotenv()
    print("Chapter 04 - Prompt Pipelines with LangChain and Ollama")
    print("Model:", os.getenv("OLLAMA_MODEL"))
    print("Type 'exit' at any prompt to quit.\n")
    try:
        chain = build_chain()
    except Exception as exc:
        print(f"Unable to initialize pipeline: {exc}")
        sys.exit(1)

    while True:
        topic = input("Topic: ").strip()
        if topic.lower() in {"exit", "quit"}:
            break
        if not topic:
            print("Please enter a topic.\n")
            continue
        audience = input("Audience (e.g., software engineers, students): ").strip()
        if audience.lower() in {"exit", "quit"}:
            break
        style = input("Style (simple, detailed, practical): ").strip()
        if style.lower() in {"exit", "quit"}:
            break
        style = style
        try:
            result = chain.invoke({"topic": topic, "audience": audience, "style": style})
            print("\n--- Response ---")
            print(result)
            print("----------------\n")
        except Exception as exc:
            print("Request failed. Check that Ollama is running, the model is downloaded, "
                  "and OLLAMA_BASE_URL is correct.")
            print(f"Details: {exc}\n")


if __name__ == "__main__":
    main()
