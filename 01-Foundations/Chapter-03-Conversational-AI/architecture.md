# Architecture — Conversational AI

## Data Flow

```
User Message ──▶ Append to History ──▶
System Prompt + History (windowed) ──▶ LLM ──▶ Reply ──▶
                                          └────────── Append to History
```

## Memory Strategies

- **Sliding window**: Keep last N messages
- **Summary**: Summarize older turns to save tokens
- **Entity extraction**: Store key facts in a structured memory

## Considerations

- Context window limits total message length
- Long conversations need summarization or pruning
- Persistent memory requires a database (e.g., PostgreSQL, Redis)
