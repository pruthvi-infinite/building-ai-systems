# Memory

Memory lets AI systems retain information across conversations or sessions.

## Types

| Type | Scope | Description |
|------|-------|-------------|
| Short-term | Single conversation | Recent message history |
| Long-term | Across sessions | User preferences, facts, past chats |
| Working | Active task | Scratchpad, current context |

## Implementation

- Sliding window of recent messages
- Summarization of older turns
- Vector database for semantic memory search
- Structured storage (key-value, graph)
