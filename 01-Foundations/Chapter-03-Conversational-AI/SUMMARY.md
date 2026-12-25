# Chapter 03 – Summary

## 1. What is Conversational AI?

Conversational AI enables applications to interact with users through multiple exchanges. It uses conversation context to interpret follow-up questions and provide responses that relate to earlier messages.

## 2. Single-turn vs Multi-turn Interaction

| Single-turn | Multi-turn |
|---|---|
| Each request can be processed independently | Earlier messages can inform later responses |
| No previous messages are required | Conversation history is included |
| Suitable for isolated questions | Suitable for ongoing conversations |

## 3. Chat Message Types

LangChain represents chat interactions using message objects.

| Message type | Purpose |
|---|---|
| `SystemMessage` | Provides behavior and role instructions to the model |
| `HumanMessage` | Represents a message from the user |
| `AIMessage` | Represents a response from the AI model |
| `ToolMessage` | Represents the result returned by a tool |

The current chapter uses system instructions in the prompt template and stores user and AI turns as `HumanMessage` and `AIMessage` objects.

## 4. Conversation History

Conversation history is the sequence of messages exchanged between the user and the AI.

In this chapter, history is maintained in a Python list:

```python
history = []
```

After each response, both sides of the exchange are appended:

```python
history.append(HumanMessage(content=user_input))
history.append(AIMessage(content=answer_text))
```

The history is passed into the prompt on the next turn.

## 5. MessagesPlaceholder

`MessagesPlaceholder` is a LangChain prompt-template component used to insert a list of messages into a prompt.

```python
prompt = ChatPromptTemplate.from_messages(
    [
        ("system", "You are a helpful assistant."),
        MessagesPlaceholder(variable_name="history"),
        ("human", "{input}"),
    ]
)
```

The `history` variable is populated at runtime with previous conversation messages.

## 6. In-Memory Conversation History

In-memory history is stored in application memory while the process is running.

**Advantages:**
- Simple to implement.
- Fast access.
- Useful for prototypes and learning.

**Limitations:**
- History is lost when the application stops.
- Does not automatically support multiple users.
- Does not provide durable storage or cross-device continuity.

## 7. Session Management

A session represents a conversation belonging to a particular user or interaction.

A multi-user application should keep histories separate, commonly by using a session identifier such as `session_id`.

Conceptual example:

```python
session_histories = {
    "session-001": [],
    "session-002": [],
}
```

The current chapter demonstrates only one in-memory conversation. It does not implement session IDs or multi-user storage.

## 8. Context Window and Conversation Growth

A model's context window limits how much input and output it can process in a request. Sending the entire conversation history on every turn increases token usage.

As conversations grow, applications may need to:
- Keep only the most recent messages.
- Summarize older conversation turns.
- Store conversation history externally and retrieve relevant parts.
- Track token usage and enforce context limits.

These strategies should preserve important information while controlling prompt size.

## 9. Advanced Concepts – Conversation Memory and Context Management

The basic example stores every turn in a Python list. Larger applications need deliberate strategies for managing history, retaining useful information, and separating conversations.

### 9.1 Window-Based Conversation History

A window-based strategy retains only the most recent messages or turns.

For example, an application may retain the last 10 messages and discard older messages from the prompt.

**Benefits:**
- Controls prompt size.
- Reduces token usage.
- Keeps recent context available.

**Trade-off:** Older information may no longer be available to answer follow-up questions.

### 9.2 Conversation Summarization

Conversation summarization condenses older messages into a shorter summary while retaining important details.

A typical flow is:

1. Accumulate conversation messages.
2. Detect when history reaches a configured size.
3. Summarize older messages.
4. Retain the summary and recent messages.
5. Include both in subsequent prompts.

**Benefits:**
- Retains important context from longer conversations.
- Reduces the amount of raw history sent to the model.

**Trade-off:** A summary may omit details or introduce inaccuracies, so important facts may need explicit validation or structured storage.

### 9.3 Persistent Conversation History

Persistent history stores messages outside application memory, such as in a relational database, document database, or a dedicated chat-history store.

**Benefits:**
- Conversations can survive application restarts.
- Users can resume previous sessions.
- Multiple application instances can access shared history.

**Considerations:**
- User and session access controls.
- Data retention and deletion policies.
- Encryption and sensitive-data handling.
- Storage costs and database performance.

### 9.4 Session-Based History

Each conversation is associated with a unique session identifier.

For example:

```python
session_histories = {
    "user-session-001": [],
    "user-session-002": [],
}
```

A real application should validate the user's authorization to access a session rather than trusting a client-provided session ID by itself.

### 9.5 Long-Term Memory vs Conversation History

Conversation history contains messages from a particular interaction. Long-term memory refers to selected information retained across conversations, such as stable preferences or user-provided facts.

| Conversation history | Long-term memory |
|---|---|
| Contains recent exchanges | Contains selected retained information |
| Usually session-scoped | Can persist across sessions |
| Can grow quickly | Should be selectively curated |
| Often includes full messages | Often stores summaries or structured facts |

Long-term memory requires explicit design for relevance, user consent, privacy, correction, and deletion.

### 9.6 Conversational RAG

Conversational RAG combines conversation context with retrieval from an external knowledge source.

A typical flow is:

1. Receive the current user question.
2. Use conversation history to interpret the question.
3. Retrieve relevant documents from a knowledge source.
4. Provide retrieved content and conversation context to the LLM.
5. Generate a context-aware answer.

For example, after asking about an employee leave policy, a user may ask, "What about contractors?" The application can interpret the follow-up using conversation history and retrieve the relevant contractor policy.

### 9.7 Choosing a Conversation Context Strategy

| Strategy | Main purpose | Typical use |
|---|---|---|
| Full in-memory history | Retain all turns during a run | Learning and prototypes |
| Window-based history | Retain recent turns | Bounded chat context |
| Summarization | Compress older exchanges | Long conversations |
| Persistent history | Retain sessions across restarts | Production chat applications |
| Long-term memory | Retain selected information across sessions | Personalized assistants |
| Conversational RAG | Combine chat context and external knowledge | Enterprise knowledge assistants |

## 10. Key Takeaways

- Conversation history enables multi-turn interactions.
- Message roles help structure model input.
- `MessagesPlaceholder` inserts prior messages into a prompt.
- In-memory history is temporary and suitable for basic demonstrations.
- Session management separates conversations.
- Context management becomes important as conversations grow.
- Conversational AI and RAG solve different problems but can be combined.
