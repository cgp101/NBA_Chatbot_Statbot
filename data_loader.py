import os
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv
import io
import pandas as pd
load_dotenv()

# Fetching Azure Storage credentials from environment variables
account_name = os.getenv("AZURE_STORAGE_ACCOUNT_NAME")
account_key = os.getenv("AZURE_STORAGE_ACCOUNT_KEY")
account_url = f"https://{account_name}.blob.core.windows.net"

# Initialize the BlobServiceClient
blob_service_client = BlobServiceClient(account_url=account_url, credential=account_key)

def load_data_from_blob(container_name, blob_name, file_format="csv"):
    """
    Fetches data from Azure Blob Storage and returns it as a DataFrame.
    
    :param container_name: Name of the blob container.
    :param blob_name: Name of the blob file.
    :param file_format: The format of the file ('csv', 'json', 'excel').
    :return: pandas DataFrame.
    """
    try:
        # Get the blob client and download the file content into memory
        blob_client = blob_service_client.get_blob_client(container_name, blob_name)
        blob_data = blob_client.download_blob()
        file_content = blob_data.readall()
        
        # Process the file based on its format
        if file_format == 'csv':
            return pd.read_csv(io.BytesIO(file_content))
        elif file_format == 'json':
            return pd.read_json(io.BytesIO(file_content))
        elif file_format == 'excel':
            return pd.read_excel(io.BytesIO(file_content))
        else:
            raise ValueError(f"Unsupported file format: {file_format}")
    except Exception as e:
        print(f"Error while loading data from blob: {e}")
        return None
