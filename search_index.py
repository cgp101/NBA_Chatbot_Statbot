from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import (
    SearchIndex,
    SearchField,
    SearchFieldDataType,
    VectorSearch,
    HnswAlgorithmConfiguration,
    VectorSearchProfile,
    SemanticConfiguration,
    SemanticPrioritizedFields,
    SemanticField,
    SemanticSearch
)
from azure.core.credentials import AzureKeyCredential
import os
from dotenv import load_dotenv

load_dotenv()

endpoint = os.getenv("AZURE_SEARCH_ENDPOINT")
key = os.getenv("AZURE_SEARCH_KEY")
index_name = os.getenv("AZURE_SEARCH_INDEX_NAME")

client = SearchIndexClient(endpoint=endpoint, credential=AzureKeyCredential(key))

fields = [
    SearchField(name="id", type=SearchFieldDataType.String, key=True, filterable=True),
    # Id acts as the primary key(unique identifier for each document)
    SearchField(name="content", type=SearchFieldDataType.String, searchable=True),
    # this is for text chunks, e.g " Curry averaged 24.5 ppg in  2024 season"
    SearchField(name="player", type=SearchFieldDataType.String, searchable=True, filterable=True),
    # This allows filtering and searching by player name
    SearchField(name="season", type=SearchFieldDataType.String, filterable=True),
    # This allows filtering by season, e.g "2023-2024"
    SearchField(name="team", type=SearchFieldDataType.String, filterable=True),
    # This allows filtering by team, e.g "Golden State Warriors" -- using full team name
    SearchField(name="team_abbrev", type=SearchFieldDataType.String, filterable=True),
    # This allows filtering by team abbreviation, e.g "LAL"
    SearchField(name="position", type=SearchFieldDataType.String, filterable=True),
    # This allows filtering by player position, e.g "PG"
    SearchField(name="source_type", type=SearchFieldDataType.String, filterable=True), 
    # From where is the stats taken from "player_stats", "team_stats", "awards"
    SearchField(name="data_source", type=SearchFieldDataType.String, filterable=True),  
    # from storage csv file  or nba_api(github)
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
    print(f"Index '{result.name}' created successfully")
except Exception as e:
    print(f"Failed to create index: {e}")