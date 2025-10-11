from qdrant_client import QdrantClient
from qdrant_client.models import Distance, VectorParams, PointStruct
import os
from dotenv import load_dotenv

load_dotenv()

def get_qdrant_client():
    """Initialize Qdrant client"""
    client = QdrantClient(
        url=os.getenv("QDRANT_URL"),
        api_key=os.getenv("QDRANT_API_KEY")
    )
    return client

def create_collection(client, collection_name="nba_stats"):
    """Create collection if it doesn't exist"""
    try:
        client.create_collection(
            collection_name=collection_name,
            vectors_config=VectorParams(
                size=1536,  # text-embedding-3-small dimensions
                distance=Distance.COSINE
            )
        )
        print(f"Collection '{collection_name}' created successfully")
    except Exception as e:
        if "already exists" in str(e):
            print(f"Collection '{collection_name}' already exists")
        else:
            print(f"Error: {e}")

if __name__ == "__main__":
    print("Testing Qdrant connection...")
    
    client = get_qdrant_client()
    
    # Test connection
    collections = client.get_collections()
    print(f"Connected! Existing collections: {len(collections.collections)}")
    
    # Create collection
    create_collection(client)