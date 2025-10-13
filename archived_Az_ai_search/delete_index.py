from azure.search.documents.indexes import SearchIndexClient
from azure.core.credentials import AzureKeyCredential
import os
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")

client = SearchIndexClient(endpoint=endpoint, credential=AzureKeyCredential(key))

try:
    client.delete_index(index_name)
    print(f"Deleted index '{index_name}'")
except Exception as e:
    print(f"Error: {e}")