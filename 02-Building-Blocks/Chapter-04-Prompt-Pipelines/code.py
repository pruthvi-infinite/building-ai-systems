"""Chapter 04: Prompt pipelines with LangChain and Gemini.

Run:
    python code.py

Configuration:
    GOOGLE_API_KEY and GEMINI_MODEL are loaded from .env using load_dotenv().
"""

import os

from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI


def build_prompt_pipeline():
    """Compose a reusable prompt, chat model, and output parser."""
    prompt = ChatPromptTemplate.from_messages(
        [
            (
                "system",
                "You are a clear and practical technical educator. "
                "Adapt explanations to the requested audience and writing style. "
                "Use accurate terminology and helpful examples.",
            ),
            (
                "human",
                "Explain the following topic.\n\n"
                "Topic: {topic}\n"
                "Target audience: {audience}\n"
                "Writing style: {style}\n\n"
                "Structure the response with a short introduction, "
                "key concepts, a practical example, and a brief summary.",
            ),
        ]
    )

    model_name = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")
    llm = ChatGoogleGenerativeAI(
        model=model_name,
        temperature=0.3,
    )

    # LCEL composes the prompt, model, and parser into one runnable pipeline.
    return prompt | llm | StrOutputParser()


def main() -> None:
    # Load environment variables from the .env file, if present.
    load_dotenv()

    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError(
            "GOOGLE_API_KEY was not found. Add it to the .env file."
        )

    topic = input("Topic: ").strip()
    audience = input("Target audience: ").strip()
    style = input("Writing style: ").strip()

    if not topic or not audience or not style:
        raise ValueError("Topic, target audience, and writing style are required.")

    chain = build_prompt_pipeline()

    print("\nGenerating response...\n")
    result = chain.invoke(
        {
            "topic": topic,
            "audience": audience,
            "style": style,
        }
    )

    print(result)


if __name__ == "__main__":
    main()
