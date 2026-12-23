# Architecture — RAG

## Pipeline

```
Query ──▶ Embedding ──▶ Vector Search ──▶ Top-k Chunks ──▶
                              └────────────▶ Prompt ──▶ LLM ──▶ Answer
```

## Components

- **Embedding Model**: text-embedding-3-small
- **Vector DB**: ChromaDB (local)
- **LLM**: gpt-4o-mini
- **Chunking**: Fixed-size or recursive character splitting

## Considerations

- Chunk size affects retrieval precision and context window usage
- Top-k determines how many chunks are retrieved
- Reranking can improve relevance before generation
