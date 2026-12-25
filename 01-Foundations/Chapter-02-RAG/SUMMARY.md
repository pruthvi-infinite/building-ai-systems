# Chapter 02 – Summary

## 1. What is RAG?

Retrieval-Augmented Generation (RAG) is an approach in which an application retrieves relevant information from an external knowledge source and provides that information to an LLM as context for generating a response.

## 2. What is semantic search?

Semantic search finds information based on meaning and context rather than requiring an exact keyword match. For example, “How much time off can an employee take?” may retrieve a passage titled “Annual leave entitlement.”

## 3. RAG workflow

1. **Load:** Extract text and metadata from source documents.
2. **Split:** Divide long text into smaller chunks with overlap.
3. **Embed:** Convert each chunk into a numerical vector.
4. **Store:** Save vectors with their text and metadata in a vector database.
5. **Retrieve:** Find relevant chunks for the user's question.
6. **Generate:** Pass retrieved context and the question to the LLM.

## 4. Components

| Component | Responsibility |
|---|---|
| `pypdf` | Extract text from PDF pages |
| `python-docx` | Extract paragraphs and table text from DOCX |
| `pathlib` | Read TXT files and handle file paths |
| LangChain `Document` | Represent text with metadata |
| `RecursiveCharacterTextSplitter` | Split text into overlapping chunks |
| `GoogleGenerativeAIEmbeddings` | Generate vector embeddings |
| Chroma | Store vectors and perform similarity search |
| `ChatGoogleGenerativeAI` | Generate the final answer |
| `ChatPromptTemplate` | Structure the context and question prompt |

## 5. Parameters used

| Parameter | Value | Purpose |
|---|---:|---|
| Chunk size | 1000 | Target chunk length in characters |
| Chunk overlap | 200 | Shared text between adjacent chunks |
| Retrieved chunks (`k`) | 4 | Number of relevant chunks requested |
| Temperature | 0.3 | Controls response randomness |

These are starting values for this demonstration, not universal settings.

## 6. Similarity search

The retriever compares the question embedding with stored chunk embeddings and returns the most similar chunks. Similarity does not, by itself, prove that a chunk answers the question.

## 7. Key distinction

- The **embedding model** converts text into vectors.
- The **vector store** stores vectors and supports retrieval.
- The **retriever** selects relevant chunks.
- The **chat model** generates the answer using the supplied context.


## 8. Advanced Concepts – Retrieval Strategies and Document Splitting

The basic RAG implementation uses similarity search and recursive character-based text splitting. However, RAG systems can use different retrieval strategies and splitting techniques depending on document structure, query complexity, and retrieval requirements.

### 8.1 Chroma Search Types

Chroma supports different retrieval strategies through LangChain's retriever interface.

#### 1. Similarity Search

Retrieves the `k` most similar chunks to the user's query based on vector similarity.

```python
retriever = vector_store.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 4}
)
```

**When to use:**
- General-purpose RAG applications.
- When retrieving the closest matching chunks is sufficient.
- Basic document question-answering systems.

#### 2. Maximum Marginal Relevance (MMR)

MMR balances relevance and diversity. Instead of returning chunks that are all very similar to one another, it attempts to retrieve relevant chunks that also provide different information.

```python
retriever = vector_store.as_retriever(
    search_type="mmr",
    search_kwargs={
        "k": 4,
        "fetch_k": 20,
        "lambda_mult": 0.5
    }
)
```

**Parameters:**
- `k`: Number of final documents to return.
- `fetch_k`: Number of candidate documents initially retrieved.
- `lambda_mult`: Controls the balance between relevance and diversity. A value closer to 1 favors relevance; a value closer to 0 favors diversity.

**When to use:**
- When multiple chunks contain overlapping information.
- When answers require information from different sections.
- When you want to reduce redundant retrieved content.

#### 3. Similarity Score Threshold

Retrieves documents only when their similarity score meets a configured threshold.

```python
retriever = vector_store.as_retriever(
    search_type="similarity_score_threshold",
    search_kwargs={
        "score_threshold": 0.7,
        "k": 4
    }
)
```

**When to use:**
- When irrelevant context should be filtered out.
- When the application should avoid passing weak matches to the LLM.
- When a minimum retrieval relevance level is required.

**Important:** The meaning and scale of similarity scores depend on the vector store's scoring implementation. Validate the threshold against your data rather than assuming that `0.7` is universally appropriate.

### 8.2 Document Splitting Techniques

Document splitting, also called chunking, divides large documents into smaller units that can be embedded and retrieved independently.

Different splitting techniques are useful for different types of content.

#### 1. Character Text Splitting

Splits text using a specified character separator and chunk size.

```python
from langchain_text_splitters import CharacterTextSplitter

splitter = CharacterTextSplitter(
    separator="\n",
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)
```

**When to use:**
- Simple text documents.
- Documents with predictable separators.
- Basic chunking requirements.

#### 2. Recursive Character Text Splitting

Attempts to split text using a hierarchy of separators, preserving larger logical units where possible.

Typical separators include:

- Paragraph breaks
- Line breaks
- Spaces
- Individual characters

```python
from langchain_text_splitters import RecursiveCharacterTextSplitter

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

chunks = splitter.split_documents(documents)
```

**When to use:**
- General-purpose document ingestion.
- PDF-extracted text and plain text.
- When a balance between chunk size and text continuity is required.

This is the technique used in the current chapter implementation.

#### 3. Token-Based Text Splitting

Splits content based on token count rather than character count.

```python
from langchain_text_splitters import TokenTextSplitter

splitter = TokenTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

chunks = splitter.split_documents(documents)
```

**When to use:**
- When controlling the approximate token size of chunks is important.
- When working with model context-window constraints.
- When character counts are not a reliable representation of token usage.

A token is not necessarily equal to one word or one character.

#### 4. Markdown Header Text Splitting

Splits Markdown documents according to their heading structure.

```python
from langchain_text_splitters import MarkdownHeaderTextSplitter

headers_to_split_on = [
    ("#", "Header 1"),
    ("##", "Header 2"),
    ("###", "Header 3")
]

splitter = MarkdownHeaderTextSplitter(
    headers_to_split_on=headers_to_split_on
)

chunks = splitter.split_text(markdown_text)
```

**When to use:**
- Technical documentation.
- README files.
- Knowledge bases organized using Markdown headings.
- Documents where section hierarchy is important.

The heading information can be retained in chunk metadata.

#### 5. Semantic Chunking

Semantic chunking groups sentences or passages based on their meaning rather than relying only on fixed character or token limits.

For example, sentences discussing employee leave policies may remain together, while a new topic about payroll begins a separate chunk.

**When to use:**
- Documents containing multiple topics.
- Knowledge bases where topic boundaries matter.
- When fixed-size chunks frequently split related information.

Semantic chunking generally requires sentence embeddings or another semantic similarity mechanism and may involve additional processing cost.

### 8.3 Quick Comparison

| Technique | Splitting basis | Suitable for |
|---|---|---|
| Character | Character separator and size | Simple text |
| Recursive Character | Hierarchical separators | General-purpose RAG |
| Token-Based | Token count | Token-aware chunking |
| Markdown Header | Document headings | Technical documentation |
| Semantic | Meaning and topic boundaries | Topic-rich documents |

### 8.4 Choosing the Right Strategy

There is no universally best splitting or retrieval strategy.

- Start with Recursive Character Text Splitting and Similarity Search for a basic RAG application.
- Use MMR when retrieved chunks are too repetitive.
- Use Similarity Score Threshold when weak matches should be excluded.
- Use Markdown Header Splitting when document structure is important.
- Use Token-Based Splitting when chunk token limits matter.
- Explore Semantic Chunking when topic boundaries are more important than fixed chunk sizes.

The quality of a RAG application depends on the combination of document extraction, chunking, embeddings, retrieval, and answer generation—not just the vector database.