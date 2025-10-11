from azure.storage.blob import BlobServiceClient
from azure.search.documents import SearchClient
from azure.core.credentials import AzureKeyCredential
from openai import AzureOpenAI
import pandas as pd
import os
from dotenv import load_dotenv
from chunker import create_text_for_embedding, create_minimal_document
import time

load_dotenv()

# Clients
openai_client = AzureOpenAI(
    api_key=os.getenv("AZURE_OPENAI_KEY"),
    api_version="2024-08-01-preview",
    azure_endpoint=os.getenv("AZURE_OPENAI_ENDPOINT")
)

search_client = SearchClient(
    endpoint=os.getenv("AZURE_SEARCH_ENDPOINT"),
    index_name=os.getenv("AZURE_SEARCH_INDEX_NAME"),
    credential=AzureKeyCredential(os.getenv("AZURE_SEARCH_KEY"))
)

blob_service = BlobServiceClient.from_connection_string(
    os.getenv("AZURE_STORAGE_CONNECTION_STRING")
)

def generate_embedding(text):
    """Generate embedding for text"""
    response = openai_client.embeddings.create(
        model=os.getenv("EMBEDDING_DEPLOYMENT_NAME"),
        input=text
    )
    return response.data[0].embedding

def process_csv(df, source_file, min_games=20):
    """Process CSV with minimal documents"""
    documents = []
    
    for row_index, row in df.iterrows():
        if pd.notna(row.get('g')) and row['g'] < min_games:
            continue
        
        text = create_text_for_embedding(row)
        embedding = generate_embedding(text)
        
        doc = create_minimal_document(row, row_index, source_file)
        doc['embedding'] = embedding
        
        documents.append(doc)
        
        if len(documents) % 50 == 0:
            print(f"    Processed {len(documents)} rows")
    
    return documents

def upload_batch(documents):
    """Upload documents to search index"""
    try:
        result = search_client.upload_documents(documents=documents)
        success = sum([1 for r in result if r.succeeded])
        return success
    except Exception as e:
        print(f"    Upload error: {e}")
        return 0

def process_file(blob_path, min_season=2017, min_games=20):
    """Process single CSV file"""
    print(f"\n{'='*60}")
    print(f"Processing {blob_path}")
    print('='*60)
    
    source_file = blob_path.split('/')[-1]
    
    blob_client = blob_service.get_blob_client(container="nba-data", blob=blob_path)
    data = blob_client.download_blob().readall()
    df = pd.read_csv(pd.io.common.BytesIO(data))
    
    print(f"  Loaded {len(df)} rows")
    
    df_filtered = df[(df['season'] >= min_season) & (df['g'] >= min_games)].copy()
    print(f"  Filtered to {len(df_filtered)} rows")
    
    documents = process_csv(df_filtered, source_file, min_games)
    
    batch_size = 100
    total_uploaded = 0
    
    for i in range(0, len(documents), batch_size):
        batch = documents[i:i+batch_size]
        uploaded = upload_batch(batch)
        total_uploaded += uploaded
        time.sleep(1)
    
    print(f"  ✓ Completed: {total_uploaded} documents uploaded")
    return total_uploaded

if __name__ == "__main__":
    
    # List of files to process
    files = [
        "raw/Player Per Game.csv",
        "raw/Advanced.csv",
        "raw/Player Totals.csv",
        "raw/Player Award Shares.csv",
        "raw/All-Star Selections.csv",
        "raw/Team Stats Per Game.csv",
        "raw/Player Shooting.csv",
        "raw/Team Summaries.csv"
    ]
    
    print("="*60)
    print("BATCH UPLOAD - 8 Files (2017-2024)")
    print("="*60)
    
    total_all = 0
    successful_files = []
    
    for file_path in files:
        try:
            uploaded = process_file(file_path, min_season=2015, min_games=20)
            total_all += uploaded
            successful_files.append(file_path.split('/')[-1])
        except Exception as e:
            print(f"\n✗ ERROR processing {file_path}: {e}")
            if "quota" in str(e).lower():
                print("\n Hit storage limit. Stopping.")
                break
    
    print("\n" + "="*60)
    print("SUMMARY")
    print("="*60)
    print(f"Total documents uploaded: {total_all}")
    print(f"Files completed: {len(successful_files)}/{len(files)}")
    print("\nSuccessful files:")
    for f in successful_files:
        print(f"  ✓ {f}")
    print("="*60)