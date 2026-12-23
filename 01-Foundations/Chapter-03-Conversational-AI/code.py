"""Chapter 03: Conversational AI — Simple memory-enabled chat."""

import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


class ConversationalAI:
    def __init__(self, system_prompt: str, max_messages: int = 10):
        self.system_prompt = system_prompt
        self.max_messages = max_messages
        self.history: list[dict] = []

    def chat(self, user_message: str) -> str:
        self.history.append({"role": "user", "content": user_message})
        messages = [
            {"role": "system", "content": self.system_prompt},
        ] + self.history[-self.max_messages :]
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
        )
        reply = response.choices[0].message.content
        self.history.append({"role": "assistant", "content": reply})
        return reply


if __name__ == "__main__":
    bot = ConversationalAI("You are a helpful assistant.")
    print(bot.chat("Hi, my name is Pruthviraj."))
    print(bot.chat("What is my name?"))
