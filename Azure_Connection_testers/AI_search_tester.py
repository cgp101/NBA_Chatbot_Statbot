from azure.search.documents.indexes import SearchIndexClient
from azure.core.credentials import AzureKeyCredential
import os
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")
credential = AzureKeyCredential(key)

index_client = SearchIndexClient(endpoint=endpoint, credential=credential)

try:
    indexes = list(index_client.list_indexes())
    print(f"Connection successful.\n Indexes: {len(indexes)}")
    for idx in indexes:
        print(f"  - {idx.name}")
except Exception as e:
    print(f"Connection failed: {e}")