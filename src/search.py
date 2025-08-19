# src/search.py

#from qdrant_client import QdrantClient
#from embeddings import get_text_embedding  # local embedding function

# Initialize Qdrant client
#import os
#client = QdrantClient(
 #   url=os.getenv("QDRANT_URL"),
  #  api_key=os.getenv("QDRANT_API_KEY")
#)

from qdrant_client import QdrantClient
from embeddings import get_text_embedding
import os

client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

def hybrid_search(query, limit=5):
    query_vector = get_text_embedding(query)  # local embedding
    results = client.search(
        collection_name="products_multimodal",
        query_vector=query_vector.tolist(),  # convert numpy array to list
        limit=limit
    )
    return results

