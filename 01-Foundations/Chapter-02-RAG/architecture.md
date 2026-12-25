# Chapter 02 – Architecture

## High-level architecture

```text
Input document (PDF / DOCX / TXT)
              |
              v
     Document extraction
              |
              v
       Text chunking
              |
              v
    Gemini embedding model
              |
              v
       Chroma vector store
              |
       Similarity search <---- User question
              |
              v
     Top 4 relevant chunks
              |
              v
       Prompt + context
              |
              v
       Gemini 2.5 Flash
              |
              v
         Final answer
```

## Main stages

### 1. Document ingestion

- PDF: `pypdf` extracts text page by page; page numbers are retained in metadata.
- DOCX: `python-docx` extracts paragraph and table text.
- TXT: Python `pathlib` reads UTF-8 text.
- Extracted content is represented as LangChain `Document` objects.

### 2. Chunking

`RecursiveCharacterTextSplitter` divides source documents into smaller pieces. The example uses a chunk size of 1000 characters and an overlap of 200 characters. Overlap helps retain context across chunk boundaries.

### 3. Embedding generation

`GoogleGenerativeAIEmbeddings` converts each chunk into a vector using `models/gemini-embedding-001`.

### 4. Vector storage

Chroma stores embeddings alongside source text and metadata. This chapter uses an in-memory vector store rebuilt for each run.

### 5. Retrieval

The retriever uses similarity search to return up to four chunks semantically close to the user's question.

### 6. Answer generation

The retrieved chunks are inserted into a prompt with the question. `ChatGoogleGenerativeAI` invokes Gemini 2.5 Flash to generate an answer. Prompt instructions guide the model but cannot guarantee correctness.

## Design boundaries

This is a foundational demonstration, not a production RAG service. It does not include OCR, persistent indexing, document versioning, access control, hybrid search, reranking, sentence-level citations, or automated evaluation.
