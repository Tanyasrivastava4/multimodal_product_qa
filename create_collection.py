from qdrant_client import QdrantClient
import os

# Connect to Qdrant using environment variables
client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

# Create or recreate the collection
client.recreate_collection(
    collection_name="products_multimodal",
    vectors_config={
        "text": {"size": 384, "distance": "Cosine"},
        "image": {"size": 512, "distance": "Cosine"}
    }
)

print("Collection 'products_multimodal' created!")
