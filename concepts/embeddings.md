# Embeddings

Embeddings are dense vector representations of text that capture semantic meaning. Similar texts have similar (closer) vectors.

## Use Cases

- Semantic search
- Retrieval for RAG
- Clustering and classification
- Duplicate detection

## Common Models

- OpenAI: `text-embedding-3-small`, `text-embedding-3-large`
- Sentence Transformers: `all-MiniLM-L6-v2`
- Cohere: `embed-english-v3.0`

## Example

```python
from openai import OpenAI
client = OpenAI()
response = client.embeddings.create(
    input="Hello world",
    model="text-embedding-3-small",
)
vector = response.data[0].embedding  # list of 1536 floats
```
