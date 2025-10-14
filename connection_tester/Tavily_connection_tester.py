from langchain_tavily import TavilySearch
import os
from dotenv import load_dotenv

load_dotenv()

print("Testing Tavily Search API...\n")

try:
    # Initialize Tavily
    tavily_search = TavilySearch(api_key=os.getenv("TAVILY_API_KEY"))
    
    # Test query
    test_query = "NBA championship 2024 winner"
    results = tavily_search.invoke(test_query)
    
    print("[PASS] Tavily Connection Successful\n")
    print(f"Test Query: {test_query}\n")
    print("Results Preview:")
    print(results[:300] + "..." if len(results) > 300 else results)
    print()
    
except Exception as e:
    print(f"[FAIL] Tavily Connection Failed: {e}\n")