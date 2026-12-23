"""Chapter 02: RAG — Minimal retrieval-augmented generation example."""

import os
from openai import OpenAI
import chromadb
from chromadb.utils import embedding_functions

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
chroma_client = chromadb.Client()
embedding_fn = embedding_functions.OpenAIEmbeddingFunction(
    api_key=os.getenv("OPENAI_API_KEY"),
    model_name="text-embedding-3-small",
)

collection = chroma_client.create_collection(
    name="docs", embedding_function=embedding_fn
)

DOCUMENTS = [
    "The capital of France is Paris.",
    "The capital of Japan is Tokyo.",
    "The capital of Canada is Ottawa.",
]

collection.add(
    documents=DOCUMENTS,
    ids=[f"doc-{i}" for i in range(len(DOCUMENTS))],
)


def rag(query: str) -> str:
    results = collection.query(query_texts=[query], n_results=1)
    context = results["documents"][0][0]
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "Answer using only the provided context."},
            {"role": "user", "content": f"Context: {context}\n\nQuestion: {query}"},
        ],
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print(rag("What is the capital of Japan?"))
