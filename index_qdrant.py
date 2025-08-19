from qdrant_client import QdrantClient
import os

client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

points = [
    {
        "id": 1,
        "vector": {"text": text_vec, "image": img_vec},  # separate embeddings
        "payload": {"product_name": "Example Product"}
    },
    # add more points...
]

client.upsert(
    collection_name="products_multimodal",
    points=points
)
