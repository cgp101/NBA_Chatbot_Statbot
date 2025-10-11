from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SearchField,
    SearchFieldDataType,
    VectorSearch,
    HnswAlgorithmConfiguration,
    VectorSearchProfile
)
from azure.core.credentials import AzureKeyCredential
import os
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")

client = SearchIndexClient(endpoint=endpoint, credential=AzureKeyCredential(key))

# Schema - using player name, id, season, source file, row index, embedding
fields = [
    SearchField(name="id", type=SearchFieldDataType.String, key=True),
    SearchField(name="player", type=SearchFieldDataType.String, filterable=True),
    SearchField(name="season", type=SearchFieldDataType.String, filterable=True),
    SearchField(name="source_file", type=SearchFieldDataType.String, filterable=True),
    SearchField(name="row_index", type=SearchFieldDataType.Int32),  # usign this we can map to csv row 
    SearchField(name="embedding", type=SearchFieldDataType.Collection(SearchFieldDataType.Single),
                vector_search_dimensions=1536, vector_search_profile_name="vector-profile")
]

vector_search = VectorSearch(
    algorithms=[HnswAlgorithmConfiguration(name="hnsw-config")],
    profiles=[VectorSearchProfile(name="vector-profile", algorithm_configuration_name="hnsw-config")]
)

index = SearchIndex(name=index_name, fields=fields, vector_search=vector_search)

try:
    result = client.create_or_update_index(index)
    print(f"Index '{result.name}' created successfully.")
except Exception as e:
    print(f"Failed to create index: {e}")