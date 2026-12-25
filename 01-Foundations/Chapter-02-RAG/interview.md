# Chapter 02 – Interview Questions

## 1. What is Retrieval-Augmented Generation (RAG)?

RAG is a pattern in which an application retrieves relevant information from an external knowledge source and supplies it to an LLM as context for generating a response.

## 2. Why is RAG useful?

It can ground responses in external or organization-specific documents and make updated information available without retraining the LLM.

## 3. What is an embedding?

An embedding is a numerical representation of content in a vector space. Similar meanings are generally represented by vectors that are closer under a chosen similarity measure.

## 4. What is a vector database?

A vector database stores vector embeddings and supports similarity search. This chapter uses Chroma to store document chunk embeddings with their text and metadata.

## 5. What is chunking, and why is it required?

Chunking divides long documents into smaller text segments. Retrieval can return focused portions instead of passing an entire large document to the LLM.

## 6. What is chunk overlap?

Overlap repeats a portion of text between adjacent chunks. It helps retain context when a relevant passage crosses a chunk boundary.

## 7. What is semantic search?

Semantic search retrieves content based on meaning rather than relying only on exact keyword matches.

## 8. What happens during retrieval?

The question is embedded and compared with stored chunk embeddings. The retriever returns chunks that are closest according to the configured similarity search.

## 9. What is the role of the LLM in this workflow?

The LLM receives retrieved context and the user's question, then generates a natural-language response.

## 10. Does RAG eliminate hallucinations?

No. Retrieval can miss information and an LLM can still produce unsupported statements. Evaluation, guardrails, and source verification remain important.

## 11. What is the difference between embeddings and a chat model?

An embedding model converts text into vectors for retrieval. A chat model generates responses from prompts and context.

## 12. Why retain document metadata?

Metadata helps identify where retrieved content originated. This chapter retains PDF page numbers and source paths.

## 13. What are the different search types available in LangChain's Chroma retriever?

The main search types are:

- **Similarity:** Retrieves the most similar chunks.
- **MMR:** Balances relevance and diversity to reduce redundant results.
- **Similarity Score Threshold:** Retrieves chunks only when their similarity score meets a configured threshold.

## 14. What is the difference between Similarity Search and MMR?

Similarity Search focuses on retrieving the closest matching chunks. MMR also considers diversity, helping retrieve relevant chunks that contain different information instead of returning highly repetitive results.

## 15. What is Maximum Marginal Relevance (MMR)?

MMR is a retrieval strategy that balances relevance to the query with diversity among retrieved documents.

It helps when multiple chunks contain similar information but the answer requires broader context.

## 16. What are `k`, `fetch_k`, and `lambda_mult` in MMR?

- `k`: Number of final chunks returned.
- `fetch_k`: Number of candidate chunks considered before selecting the final results.
- `lambda_mult`: Controls the balance between relevance and diversity.

A higher `lambda_mult` favors relevance, while a lower value favors diversity.

## 17. What is Similarity Score Threshold?

It is a retrieval strategy that filters out documents whose similarity scores do not meet a configured threshold.

It helps prevent weakly related chunks from being passed to the LLM.

The threshold must be calibrated for the selected vector store and scoring method.

## 18. What is the difference between Character Text Splitting and Recursive Character Text Splitting?

Character Text Splitting uses a specified separator and chunk size.

Recursive Character Text Splitting attempts multiple separators in sequence to preserve larger logical units, such as paragraphs and sentences, wherever possible.

## 19. What is Token-Based Text Splitting?

Token-Based Text Splitting divides text according to token count rather than character count.

It is useful when controlling the approximate token size of chunks for model context-window constraints.

## 20. What is Markdown Header Text Splitting?

It splits Markdown content according to headings such as `#`, `##`, and `###`.

It is useful for technical documentation and knowledge bases because it can preserve document hierarchy as metadata.

## 21. What is Semantic Chunking?

Semantic Chunking groups text according to meaning and topic boundaries rather than relying only on fixed character or token limits.

It can help preserve related information together when documents contain multiple topics.

## 22. Which text-splitting technique is suitable for general-purpose RAG?

Recursive Character Text Splitting is a common starting point because it attempts to preserve logical text boundaries while controlling chunk size and overlap.

However, the best technique depends on the structure and content of the documents.

## 23. How do you choose the right chunk size and overlap?

Chunk size and overlap should be selected based on document structure, retrieval quality, and the amount of context required by the application.

Smaller chunks provide more focused retrieval, while larger chunks retain more surrounding context. Overlap helps preserve information across chunk boundaries.

The values should be evaluated using representative questions and documents rather than selected arbitrarily.

## 24. Does using a different search type require a different embedding model?

No. Similarity Search, MMR, and Similarity Score Threshold are retrieval strategies. They can generally use the same stored embeddings, provided the vector store supports the selected retrieval operation.

## 25. Can we combine different document-splitting techniques in one RAG application?

Yes. Different document types can use different splitting strategies. For example, Markdown documentation can be split using headings, while plain text can use Recursive Character Text Splitting.

The resulting chunks can then be embedded and stored in a common vector store, provided their embedding dimensions and configurations are compatible.