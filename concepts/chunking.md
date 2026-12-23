# Chunking

Chunking splits large documents into smaller pieces for embedding and retrieval.

## Strategies

| Strategy | Description | Best For |
|----------|-------------|----------|
| Fixed-size | Split by character count | Simple, fast |
| Recursive | Split by paragraphs, then sentences | Preserves structure |
| Semantic | Split by meaning boundaries | Context preservation |
| Document-based | Split by pages/sections | Structured docs |

## Considerations

- Chunk too small: loses context
- Chunk too large: exceeds context window, dilutes relevance
- Overlap: helps maintain context across chunk boundaries
