"""Chapter 03: Multi-turn conversational AI with LangChain and Gemini.

Run:
    python code.py

Commands:
    clear       Clear the current conversation history.
    exit / quit End the conversation.
"""

import os

from langchain_core.messages import AIMessage, HumanMessage
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_google_genai import ChatGoogleGenerativeAI


CHAT_MODEL = "gemini-2.5-flash"
SYSTEM_INSTRUCTIONS = (
    "You are a helpful conversational AI assistant. "
    "Use the conversation history to understand follow-up questions. "
    "If the history does not contain information needed to answer, "
    "ask the user for clarification rather than inventing personal details."
)


def build_chain():
    """Create a prompt that includes prior messages and the current input."""
    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", SYSTEM_INSTRUCTIONS),
            MessagesPlaceholder(variable_name="history"),
            ("human", "{input}"),
        ]
    )

    llm = ChatGoogleGenerativeAI(
        model=CHAT_MODEL,
        temperature=0.3,
    )

    return prompt | llm


def main() -> None:
    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError(
            "Set the GOOGLE_API_KEY environment variable before running."
        )

    chain = build_chain()
    history = []

    print(f"Conversational AI ({CHAT_MODEL})")
    print("Type 'clear' to reset the conversation or 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()

        if not user_input:
            continue

        command = user_input.lower()

        if command in {"exit", "quit"}:
            print("AI: Goodbye!")
            break

        if command == "clear":
            history.clear()
            print("AI: Conversation history cleared.\n")
            continue

        response = chain.invoke(
            {
                "history": history,
                "input": user_input,
            }
        )

        answer = response.content[0]["text"]
        if isinstance(answer, str):
            answer_text = answer
        else:
            # Handle structured/multipart model content in a readable way.
            answer_text = str(answer)

        print(f"\nAI: {answer_text}\n")

        # Keep both sides of the exchange for the next turn.
        history.append(HumanMessage(content=user_input))
        history.append(AIMessage(content=answer_text))


if __name__ == "__main__":
    main()
