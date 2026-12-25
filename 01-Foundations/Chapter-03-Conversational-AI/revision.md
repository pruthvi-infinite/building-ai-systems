# Chapter 03 – Quick Revision

## Core flow

**User message → Add history to prompt → Invoke LLM → Receive response → Update history**

## Key components

| Component | Responsibility |
|---|---|
| `ChatPromptTemplate` | Structures the prompt |
| `MessagesPlaceholder` | Inserts previous messages |
| `HumanMessage` | Represents user input |
| `AIMessage` | Represents AI output |
| `ChatGoogleGenerativeAI` | Invokes Gemini |
| Python list | Holds in-memory conversation history |

## Important concepts

- **Single-turn:** An independent request and response.
- **Multi-turn:** Multiple exchanges that use prior conversation context.
- **Conversation history:** Messages exchanged in a conversation.
- **Session:** A bounded conversation associated with a session identifier.
- **Context window:** The token capacity available to a model request.
- **Persistent history:** Conversation data stored outside process memory.
- **Long-term memory:** Selected information retained across conversations.
- **Conversational RAG:** Conversation context combined with external retrieval.

## Advanced context strategies

| Strategy | What it does |
|---|---|
| Full history | Sends all retained messages |
| Window-based | Sends only recent messages |
| Summarization | Compresses older conversation turns |
| Persistent storage | Saves history outside application memory |
| Long-term memory | Retains selected information across sessions |
| Conversational RAG | Uses history to interpret questions and retrieves external knowledge |

## Run the application

```bash
python code.py
```

## Interactive commands

- `clear` – clears the current in-memory history.
- `exit` or `quit` – exits the application.

## Remember

- A chat model does not automatically retain application conversation history between independent calls.
- The application must supply the relevant history in each request.
- In-memory history disappears when the process ends.
- Long conversations require context management.
- Conversation history and external knowledge retrieval are different concepts.
