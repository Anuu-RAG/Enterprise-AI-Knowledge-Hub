from langchain_qdrant import QdrantVectorStore
from langchain_openai import OpenAIEmbeddings

from backend.config import settings


COLLECTION_NAME = "enterprise_knowledge"


def get_embeddings():
    return OpenAIEmbeddings(
        model="text-embedding-3-small",
        api_key=settings.OPENAI_API_KEY,
    )


def get_vector_store():
    embeddings = get_embeddings()

    return QdrantVectorStore.from_existing_collection(
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        url=settings.QDRANT_URL,
        api_key=settings.QDRANT_API_KEY,
    )