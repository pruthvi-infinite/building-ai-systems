# Interview — Conversational AI

## Q1. How do you handle context window limits in long conversations?

**A:** Use a sliding window to keep recent messages, summarize older turns, or compress history into a structured memory store.

## Q2. What is the role of the system message in a multi-turn chat?

**A:** It defines the assistant's persona and behavior and remains constant across all turns.

## Q3. How is conversational AI different from stateless LLM calls?

**A:** It maintains state (history) across turns so the model can reference earlier messages.
