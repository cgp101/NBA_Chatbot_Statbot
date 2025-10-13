from azure.storage.blob import BlobServiceClient
from openai import AzureOpenAI
from qdrant_client import QdrantClient
from qdrant_client.models import PointStruct
import pandas as pd
import os
import uuid
from dotenv import load_dotenv
from data_chunkers.chunker import create_text_for_embedding
from data_chunkers.chunker_eos_teams import create_text_for_embedding as create_eos_text
from tqdm import tqdm
import time

load_dotenv()

# Initialize clients
openai_client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2024-08-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

qdrant_client = QdrantClient(
    url=os.getenv("QDRANT_URL"),
    api_key=os.getenv("QDRANT_API_KEY")
)

blob_service = BlobServiceClient.from_connection_string(
    os.getenv("AZURE_STORAGE_CONNECTION_STRING")
)

def generate_embedding(text):
    """Generate embedding using Azure OpenAI"""
    response = openai_client.embeddings.create(
        model=os.getenv("EMBEDDING_DEPLOYMENT_NAME"),
        input=text
    )
    return response.data[0].embedding

def process_row(row, row_index, source_file):
    """Process single row into Qdrant point"""
    try:
        # Choose appropriate chunker based on file
        if "End of Season Teams" in source_file:
            text = create_eos_text(row, source_file)
        else:
            text = create_text_for_embedding(row, source_file)
        
        embedding = generate_embedding(text)
        
        payload = {
            "player": str(row.get('player', '')),
            # fallback technique for team and league, first it gets the team if not found it gets the league
            # if league is also not found it returns empty string.
            "team": str(row.get('team', row.get('lg', ''))), 
            "season": int(row.get('season', 0)),
            "source_file": source_file,
            "row_index": int(row_index),
            "content": text
        }
        
        point = PointStruct(
            id=str(uuid.uuid4()),
            vector=embedding,
            payload=payload
        )
        
        return point
    except Exception as e:
        print(f"  Error processing row {row_index}: {e}")
        return None

def upload_batch(points, collection_name="nba_stats"):
    """Upload batch of points to Qdrant"""
    try:
        qdrant_client.upsert(collection_name=collection_name, points=points)
        return len(points)
    except Exception as e:
        print(f"  Upload error: {e}")
        return 0

def process_file(blob_path, min_season=2010, min_games=20):
    """Process single CSV file"""
    source_file = blob_path.split('/')[-1]
    
    # Download
    blob_client = blob_service.get_blob_client(container="nba-data", blob=blob_path)
    data = blob_client.download_blob().readall()
    df = pd.read_csv(pd.io.common.BytesIO(data))
    
    # Filter
    df_filtered = df[df['season'] >= min_season].copy()
    if 'g' in df_filtered.columns:
        df_filtered = df_filtered[df_filtered['g'] >= min_games]
    
    # Process rows with progress bar
    points = []
    for row_index, row in tqdm(df_filtered.iterrows(), 
                                 total=len(df_filtered), 
                                 desc=f"  Processing {source_file}",
                                 leave=False):
        point = process_row(row, row_index, source_file)
        if point:
            points.append(point)
    
    # Upload in batches
    batch_size = 100
    total_uploaded = 0
    
    for i in range(0, len(points), batch_size):
        batch = points[i:i+batch_size]
        uploaded = upload_batch(batch)
        total_uploaded += uploaded
        time.sleep(0.5)
    
    return total_uploaded

if __name__ == "__main__":
    
    files = [
        "raw/End of Season Teams.csv",
        #"raw/Player Per Game.csv",
        #"raw/Player Totals.csv",
        #"raw/Advanced.csv",
        #"raw/Player Shooting.csv",
        #"raw/Player Play By Play.csv",
        #"raw/Player Season Info.csv",
        #"raw/Player Award Shares.csv",
        #"raw/Team Stats Per Game.csv",
        #"raw/Team Summaries.csv",
        #"raw/Opponent Stats Per Game.csv",
        #"raw/All-Star Selections.csv",
        #"raw/Draft Pick History.csv"
    ]
    
    print("\nUploading NBA Data to Qdrant")
    print("Final 13 Files | 15 Seasons (2010-2025)\n")
    
    total_all = 0
    successful = 0
    
    # Process files with progress bar
    for file_path in tqdm(files, desc="Overall Progress"):
        try:
            uploaded = process_file(file_path, min_season=2010, min_games=20)
            total_all += uploaded
            successful += 1
        except Exception as e:
            tqdm.write(f"ERROR: {file_path} - {e}")
    
    print(f"\nCompleted: {total_all} documents | {successful}/13 files\n")