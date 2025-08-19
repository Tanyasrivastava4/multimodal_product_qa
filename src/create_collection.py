from qdrant_client import QdrantClient
import os

client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

# Drop existing collection (if exists)
try:
    client.delete_collection(collection_name="products_multimodal")
except:
    pass

# Recreate collection with default vector of size 384 (all-MiniLM-L6-v2 embedding size)
client.recreate_collection(
    collection_name="products_multimodal",
    vectors_config={"size": 384, "distance": "Cosine"}
)

print("Collection created successfully!")
