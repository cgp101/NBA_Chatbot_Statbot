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

blob_service_client = BlobServiceClient(account_url=account_url, credential=account_key)

try:
    # All containers in the account
    containers = blob_service_client.list_containers()
    for container in containers:
        print(f"Container: {container['name']}")
        container_client = blob_service_client.get_container_client(container['name'])
        
        # List blobs in the container
        blobs = container_client.list_blobs()
        directories = set()

        for blob in blobs:
            blob_name = blob['name']
            directory = blob_name.split('/')[0]
            directories.add(directory)
        # List directories and files under each container
        if not directories:
            print("  No virtual directories found.")
        for directory in directories:
            print(f"  Virtual Directory: {directory}")
            files_in_directory = [blob for blob in container_client.list_blobs(name_starts_with=directory + '/')]
            if files_in_directory:
                for blob in files_in_directory:
                    print(f"    File: {blob['name']}")
            else:
                print(f"    No files in directory {directory}")
except Exception as e:
    print(f"Error: {e}")