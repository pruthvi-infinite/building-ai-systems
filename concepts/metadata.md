# Metadata

Metadata is structured data attached to documents or chunks to enable filtering and better retrieval.

## Examples

- Source URL
- Document title
- Author
- Date created
- Category / tags
- Chunk index

## Use in RAG

Filter vectors by metadata before similarity search:

```python
collection.query(
    query_texts=["What is the policy?"],
    where={"category": "hr-policy"},
    n_results=5,
)
```
