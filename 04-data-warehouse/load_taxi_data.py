import os
import sys
import time
import urllib.request
from google.cloud import storage
from google.api_core.exceptions import NotFound
from concurrent.futures import ThreadPoolExecutor

BUCKET_NAME = "dezoomcamp_hw3_2025"
client =storage.Client()

init_url = "https://d37ci6vzurychx.cloudfront.net/trip-data/yellow_tripdata_2024-"
month = [f"{i:02d}" for i in range(1, 13)]
download_dir = "./data"
chunk_size = 1024 * 1024 * 8  # 8 MB

os.makedirs(download_dir, exist_ok=True)
bucket = client.bucket(BUCKET_NAME)

def download_file(month):
    url = f"{init_url}-{month}.parquet"
    file_path = os.path.join(download_dir, f"yellow_tripdata_2024-{month}.parquet")
    
    try:
        if not os.path.exists(file_path):
            print(f"Downloading {url}...")
            urllib.request.urlretrieve(url, file_path)
            print(f"Downloaded to {file_path}")
        else:
            print(f"File {file_path} already exists. Skipping download.")

    except Exception as e:
        print(f"Error downloading {url}: {e}")
        return None
    
    return file_path  