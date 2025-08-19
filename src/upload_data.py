from qdrant_client import QdrantClient
from embeddings import get_text_embedding
import os
import pandas as pd

# Initialize Qdrant client
client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

# Load CSV
df = pd.read_csv("data/products.csv")

points = []
for idx, row in df.iterrows():
    text_vec = get_text_embedding(row['name'])  # generate embedding
    point = {
        "id": idx,
        "vector": text_vec.tolist(),  # default vector
        "payload": {
            "product_name": row['name'],
            "price": row['price'],
            "eco_friendly": row['eco_friendly']
        }
    }
    points.append(point)

# Upsert points into Qdrant
client.upsert(
    collection_name="products_multimodal",
    points=points
)

print("Data uploaded successfully!")
