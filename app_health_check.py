import os
from dotenv import load_dotenv
from openai import AzureOpenAI
from qdrant_client import QdrantClient
from langchain_tavily import TavilySearch

load_dotenv()

def check_openai():
    """Test Azure OpenAI connection"""
    try:
        client = AzureOpenAI(
            api_key=os.getenv("AZURE_OPENAI_KEY"),
            api_version="2024-12-01-preview",
            azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
        )
        
        # Test embedding
        client.embeddings.create(
            model=os.getenv("EMBEDDING_DEPLOYMENT_NAME"),
            input="test"
        )
        
        # Test chat
        client.chat.completions.create(
            model=os.getenv("CHAT_DEPLOYMENT_NAME"),
            messages=[{"role": "user", "content": "test"}],
            max_completion_tokens=10
        )
        
        print("[PASS] Azure OpenAI: Embeddings & Chat")
        return True
    except Exception as e:
        print(f"[FAIL] Azure OpenAI: {e}")
        return False

def check_qdrant():
    """Test Qdrant connection"""
    try:
        client = QdrantClient(
            url=os.getenv("QDRANT_URL"),
            api_key=os.getenv("QDRANT_API_KEY")
        )
        
        collection_info = client.get_collection("nba_stats")
        doc_count = collection_info.points_count
        
        print(f"[PASS] Qdrant: Connected ({doc_count} documents)")
        return True
    except Exception as e:
        print(f"[FAIL] Qdrant: {e}")
        return False

def check_storage():
    """Test Azure Storage connection"""
    try:
        from azure.storage.blob import BlobServiceClient
        
        blob_service = BlobServiceClient.from_connection_string(
            os.getenv("AZURE_STORAGE_CONNECTION_STRING")
        )
        
        container_client = blob_service.get_container_client("nba-data")
        blobs = list(container_client.list_blobs())
        
        print(f"[PASS] Azure Storage: {len(blobs)} files found")
        return True
    except Exception as e:
        print(f"[FAIL] Azure Storage: {e}")
        return False

def check_tavily():
    """Test Tavily Search API connection"""
    try:
        tavily_search = TavilySearch(api_key=os.getenv("TAVILY_API_KEY"))
        
        # Simple test search
        results = tavily_search.invoke("NBA test query")
        
        print("[PASS] Tavily Search: Connected")
        return True
    except Exception as e:
        print(f"[FAIL] Tavily Search: {e}")
        return False

def check_env_vars():
    """Check all required environment variables"""
    required = [
        "AZURE_OPENAI_ENDPOINT",
        "AZURE_OPENAI_KEY",
        "EMBEDDING_DEPLOYMENT_NAME",
        "CHAT_DEPLOYMENT_NAME",
        "AZURE_STORAGE_CONNECTION_STRING",
        "QDRANT_URL",
        "QDRANT_API_KEY",
        "TAVILY_API_KEY"
    ]
    
    missing = [var for var in required if not os.getenv(var)]
    
    if missing:
        print(f"[FAIL] Environment Variables: Missing {missing}")
        return False
    
    print("[PASS] Environment Variables: All present")
    return True

def run_health_check():
    """Run all health checks"""
    print("="*50)
    print("NBA Chatbot Health Check")
    print("="*50 + "\n")
    
    results = {
        "Environment Variables": check_env_vars(),
        "Azure OpenAI": check_openai(),
        "Qdrant Vector DB": check_qdrant(),
        "Azure Storage": check_storage(),
        "Tavily Search API": check_tavily()
    }
    
    print("\n" + "="*50)
    passed = sum(results.values())
    total = len(results)
    
    if passed == total:
        print(f"All checks passed ({passed}/{total})")
        print("Ready to proceed!")
    else:
        print(f"Some checks failed ({passed}/{total})")
        print("Fix issues before proceeding.")
    print("="*50)
    
    return passed == total

if __name__ == "__main__":
    run_health_check()