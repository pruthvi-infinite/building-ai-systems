# Chapter 02 – Quick Revision

## RAG pipeline

**Load → Split → Embed → Store → Retrieve → Generate**

| Stage | What happens | Chapter component |
|---|---|---|
| Load | Extract text from source files | `pypdf`, `python-docx`, `pathlib` |
| Split | Divide text into overlapping chunks | `RecursiveCharacterTextSplitter` |
| Embed | Convert chunks into vectors | `GoogleGenerativeAIEmbeddings` |
| Store | Store vectors and text | Chroma |
| Retrieve | Find relevant chunks | Chroma retriever |
| Generate | Answer using retrieved context | `ChatGoogleGenerativeAI` |

## Key terms

- **RAG:** Retrieval-Augmented Generation.
- **Embedding:** Numerical vector representation of content.
- **Chunk:** A smaller segment of a source document.
- **Chunk overlap:** Text shared between adjacent chunks.
- **Vector store:** A system that stores vectors and supports similarity search.
- **Retriever:** Component that finds relevant stored content for a query.
- **Context:** Retrieved information supplied to the LLM.

## Values used in this example

- Chunk size: `1000`
- Chunk overlap: `200`
- Retrieved chunks (`k`): `4`
- Chat model: `gemini-2.5-flash`
- Embedding model: `models/gemini-embedding-001`

## Run command

```bash
python code.py ./documents/company-policy.pdf "What is the leave policy?"
```

## Remember

- Similarity search retrieves likely relevant chunks; it does not guarantee correctness.
- The LLM generates the final response; the vector database does not generate answers.
- Better chunking and retrieval improve the context supplied to the LLM.
- Scanned PDFs require OCR, which this chapter does not implement.
