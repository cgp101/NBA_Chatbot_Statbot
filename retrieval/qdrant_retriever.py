from qdrant_client import QdrantClient
from openai import AzureOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Two clients:
# Qdrant Client - to search our vector database
# Azure OpenAI Client - to generate embeddings for queries

qdrant_client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

openai_client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2024-08-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

def generate_query_embedding(query):
    """Convert user's text query into a vector embedding"""
    response = openai_client.embeddings.create(
        model=os.getenv("EMBEDDING_DEPLOYMENT_NAME"),  # text-embedding-3-small
        input=query
    )
    # Extract embedding vector from the response
    return response.data[0].embedding

def search_similar_documents(query, top_k=6):  # Vector Search, returning top 6 documents
    """Find the most relevant NBA statistics based on user query"""
    
    # Convert query to embedding
    query_embedding = generate_query_embedding(query)
    
    # Search Qdrant for similar vectors (using new API)
    search_results = qdrant_client.query_points(
        collection_name="nba_stats",
        query=query_embedding,  # Query vector embedding (new API uses 'query' not 'query_vector')
        limit=top_k,
        with_payload=True  # Include metadata (player, team, season, content)
    )
    
    # Formatting results
    documents = []
    for result in search_results.points:
        # Metadata (.payload) + similarity score (.score) -> result
        doc = {
            "content": result.payload.get("content", ""),
            "player": result.payload.get("player", ""),
            "team": result.payload.get("team", ""),
            "season": result.payload.get("season", ""),
            "source": result.payload.get("source_file", ""),
            "score": result.score  # Similarity score between query and document
                                   # range 0 to 1, higher is more similar
        }
        documents.append(doc)
    
    return documents

if __name__ == "__main__":
    # Testing retrieval function
    test_query = "MVP of 2025 season?"
    
    print(f"Query: {test_query}\n")
    
    # Search and get top 3 most relevant documents
    results = search_similar_documents(test_query, top_k=3)
    
    for i, doc in enumerate(results, 1):
        print(f"Result {i} (Score: {doc['score']:.4f}):")
        print(f"  {doc['content']}")
        print(f"  Source: {doc['source']}\n")