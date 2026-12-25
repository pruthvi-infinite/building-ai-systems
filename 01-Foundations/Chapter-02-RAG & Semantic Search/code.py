"""Chapter 02: Basic vector-based RAG with LangChain, Chroma, and Gemini.

Usage:
    python code.py ./documents/company-policy.pdf "What is the leave policy?"

Supported input formats: PDF, DOCX, TXT.
"""

import os
import sys
from pathlib import Path

from docx import Document as DocxDocument
from pypdf import PdfReader
from langchain_core.documents import Document
from langchain_core.prompts import ChatPromptTemplate
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma

EMBEDDING_MODEL = "models/gemini-embedding-001"
CHAT_MODEL = "gemini-2.5-flash"


def load_document(file_path: Path) -> list[Document]:
    """Load PDF, DOCX, or TXT content into LangChain Document objects."""
    suffix = file_path.suffix.lower()
    documents: list[Document] = []

    if suffix == ".pdf":
        reader = PdfReader(str(file_path))
        for page_number, page in enumerate(reader.pages, start=1):
            content = page.extract_text() or ""
            if content.strip():
                documents.append(Document(
                    page_content=content,
                    metadata={"source": str(file_path), "page": page_number},
                ))

    elif suffix == ".docx":
        docx_file = DocxDocument(str(file_path))
        parts = [p.text for p in docx_file.paragraphs if p.text.strip()]
        for table in docx_file.tables:
            for row in table.rows:
                row_text = " | ".join(cell.text.strip() for cell in row.cells if cell.text.strip())
                if row_text:
                    parts.append(row_text)
        content = "\n".join(parts)
        if content.strip():
            documents.append(Document(page_content=content, metadata={"source": str(file_path)}))

    elif suffix == ".txt":
        content = file_path.read_text(encoding="utf-8")
        if content.strip():
            documents.append(Document(page_content=content, metadata={"source": str(file_path)}))

    else:
        raise ValueError("Supported formats are PDF, DOCX, and TXT.")

    return documents


def main() -> None:
    if len(sys.argv) < 3:
        raise SystemExit('Usage: python code.py <document_path> "<question>"')

    if not os.getenv("GOOGLE_API_KEY"):
        raise RuntimeError("Set the GOOGLE_API_KEY environment variable before running.")

    file_path = Path(sys.argv[1]).expanduser()
    question = " ".join(sys.argv[2:]).strip()

    if not file_path.is_file():
        raise FileNotFoundError(f"Document not found: {file_path}")
    if not question:
        raise ValueError("Please provide a question about the document.")

    # 1. Load the source document.
    documents = load_document(file_path)
    if not documents:
        raise ValueError(
            "No text was extracted from the supplied document. "
            "Scanned PDFs require OCR, which is not included in this chapter."
        )

    # 2. Split documents into smaller, overlapping chunks.
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_documents(documents)
    if not chunks:
        raise ValueError("Document splitting produced no text chunks.")

    # 3. Initialize the embedding model.
    embeddings = GoogleGenerativeAIEmbeddings(model=EMBEDDING_MODEL)

    # 4. Build an in-memory Chroma vector store for this run.
    # Rebuilding it prevents duplicate chunks accumulating across executions.
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name="rag_documents",
    )

    # 5. Retrieve the most relevant chunks for the question.
    retriever = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 4},
    )
    retrieved_documents = retriever.invoke(question)
    if not retrieved_documents:
        raise ValueError("No relevant document chunks were retrieved.")

    context = "\n\n".join(doc.page_content for doc in retrieved_documents)

    # 6. Supply retrieved context and the question to the LLM.
    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Answer using only the context provided. "
            "If the context does not contain the answer, say that "
            "the supplied document does not provide enough information. "
            "Do not invent facts.\n\nContext:\n{context}",
        ),
        ("human", "{question}"),
    ])

    llm = ChatGoogleGenerativeAI(model=CHAT_MODEL, temperature=0.3)
    response = (prompt | llm).invoke({"context": context, "question": question})

    print("\nAnswer:\n")
    print("Type:", response.content[0]["type"])
    print("Text:", response.content[0]["text"])
    print("\nRetrieved sources:\n")
    for index, document in enumerate(retrieved_documents, start=1):
        print(f"{index}. {document.metadata}")


if __name__ == "__main__":
    main()
