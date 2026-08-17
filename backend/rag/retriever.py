from langchain_qdrant import QdrantVectorStore

from backend.rag.vector_store import get_embeddings, COLLECTION_NAME
from backend.config import settings


def get_retriever(user_role: str):

    embeddings = get_embeddings()

    vector_store = QdrantVectorStore.from_existing_collection(
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        url=settings.QDRANT_URL,
        api_key=settings.QDRANT_API_KEY,
    )

    retriever = vector_store.as_retriever(
        search_kwargs={
            "k": 4,
            "filter": {
                "must": [
                    {
                        "key": "metadata.access_roles",
                        "match": {
                            "value": user_role
                        }
                    }
                ]
            }
        }
    )

    return retriever