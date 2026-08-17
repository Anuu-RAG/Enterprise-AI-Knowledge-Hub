from langchain_qdrant import QdrantVectorStore

from backend.rag.ingestion import (
    load_documents,
    split_documents,
)

from backend.rag.vector_store import (
    get_embeddings,
    COLLECTION_NAME,
)

from backend.config import settings


def index_documents():

    print("Loading documents...")

    documents = load_documents()

    print(f"Loaded {len(documents)} pages.")

    chunks = split_documents(documents)

    print(f"Created {len(chunks)} chunks.")

    print("Creating embeddings and uploading to Qdrant...")

    embeddings = get_embeddings()

    QdrantVectorStore.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        url=settings.QDRANT_URL,
        api_key=settings.QDRANT_API_KEY,
    )

    print("Documents successfully indexed!")


if __name__ == "__main__":
    index_documents()