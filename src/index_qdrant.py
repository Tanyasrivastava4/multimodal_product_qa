import pandas as pd
from qdrant_client import QdrantClient
from qdrant_client.http.models import VectorParams
from PIL import Image
import numpy as np
from sentence_transformers import SentenceTransformer

# Load CSV
df = pd.read_csv("data/products.csv")

# Initialize Qdrant client
client = QdrantClient(
    url="YOUR_QDRANT_URL",
    api_key="YOUR_QDRANT_API_KEY"
)

# Check if collection exists; if not, create it
if "products_multimodal" not in [c.name for c in client.get_collections()]:
    client.create_collection(
        collection_name="products_multimodal",
        vectors=VectorParams(size=384, distance="Cosine")  # Adjust size based on embedding model
    )

# Load embedding model
model = SentenceTransformer("all-MiniLM-L6-v2")

# Index data
for idx, row in df.iterrows():
    text_embedding = model.encode(row["name"] + " " + str(row["price"]))
    
    # Optional: load image and compute image embeddings here
    
    client.upsert(
        collection_name="products_multimodal",
        points=[
            {
                "id": idx,
                "vector": text_embedding.tolist(),
                "payload": row.to_dict()
            }
        ]
    )

print("Data indexed successfully!")

