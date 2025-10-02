import os
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import pandas as pd
import io

load_dotenv()

class NBA_DataReader:
    def __init__(self):
        account_name = os.getenv("AZURE_STORAGE_ACCOUNT_NAME")
        account_key = os.getenv("AZURE_STORAGE_ACCOUNT_KEY")
        account_url = f"https://{account_name}.blob.core.windows.net"
        
        self.blob_service_client = BlobServiceClient(
            account_url=account_url, 
            credential=account_key
        )
        self.container_name = "nba-data"
    
    def read_csv(self, file_name, folder="raw"):
        """
        Read CSV file from Azure Storage
        Args:
            file_name: Name of the CSV file (e.g., "Player Per Game.csv")
            folder: Folder in container (default: "raw")
        Returns:
            pandas DataFrame
        """
        try:
            blob_path = f"{folder}/{file_name}"
            blob_client = self.blob_service_client.get_blob_client(
                container=self.container_name,
                blob=blob_path
            )
            
            # Download blob data
            blob_data = blob_client.download_blob()
            data = blob_data.readall()
            
            # Convert to DataFrame
            df = pd.read_csv(io.BytesIO(data))
            
            print(f"Loaded {file_name}: {len(df)} rows, {len(df.columns)} columns")
            return df
            
        except Exception as e:
            print(f" Error loading {file_name}: {e}")
            return None
        
if __name__ == "__main__":
    reader = NBA_DataReader()
    
    df = reader.read_csv("Player Per Game.csv")
    print(df.head())