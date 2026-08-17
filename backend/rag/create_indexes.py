from qdrant_client import QdrantClient, models

from backend.config import settings


COLLECTION_NAME = "enterprise_knowledge"


client = QdrantClient(
    url=settings.QDRANT_URL,
    api_key=settings.QDRANT_API_KEY,
)


client.create_payload_index(
    collection_name=COLLECTION_NAME,
    field_name="metadata.access_roles",
    field_schema=models.PayloadSchemaType.KEYWORD,
)

print("Payload index created successfully.")