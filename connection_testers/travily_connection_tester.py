from langchain_tavily import TavilySearch
import sys
import os
from dotenv import load_dotenv
load_dotenv()

# Initialize Tavily
tavily_search = TavilySearch(
    api_key=os.getenv("TAVILY_API_KEY"),
    max_results=3
)
print("Testing Tavily Search API...\n")

try:
    # Simple test query
    results = tavily_search.invoke({"query": "NBA championship 2025 winner"})
    print(f"✓ Connection successful!")
    print(f"✓ Found {len(results)} results\n")
    print("Results:", results)
    
except Exception as e:
    print(f"✗ Connection failed: {e}")