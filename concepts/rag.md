# RAG (Retrieval-Augmented Generation)

RAG combines an information retrieval system with a generative LLM to ground responses in external data.

## Pipeline

1. **Index**: Chunk documents, embed them, store in vector DB
2. **Retrieve**: Embed user query, search vector DB for top-k chunks
3. **Augment**: Inject retrieved chunks into the prompt
4. **Generate**: LLM produces answer using context

## Benefits

- Reduces hallucinations
- Grounds answers in up-to-date data
- Cites sources for transparency
- No fine-tuning needed for new knowledge
