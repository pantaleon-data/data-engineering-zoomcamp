import os
import sys
import time
import urllib.request
from google.cloud import storage
from google.api_core.exceptions import NotFound, Forbidden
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

def create_bucket(bucket_name):
    try:
        # get bucket details
        bucket = client.get_bucket(bucket_name)

        # check if the bucket belongs to the current project
        project_bucket_ids = [bckt.id for bckt in client.list_buckets()]

        if bucket_name in project_bucket_ids:
            print(f"Bucket '{bucket_name}' already exists and belongs to the current project. Proceeding... ")
        else:
            print(f"Bucket '{bucket_name}' already exists but does not belong to the current project.")
            print("Please check your Google Cloud project settings or use a different bucket name.")
            sys.exit(1)

    except NotFound:
        # if the bucket doesn't exist, create it
        bucket = client.create_bucket(bucket_name)
        print(f"Bucket '{bucket_name}' created successfully.")

    except Forbidden:
        # if the request is forbidden, it means the bucket exists but belongs to another project
        print(f"Bucket '{bucket_name}' already exists but you do not have permission to access it.")
        print("Please check your Google Cloud project settings or use a different bucket name.")
        sys.exit(1)

def verify_gcs_upload(blob_name):
    return storage.Blob(bucket=bucket, name=blob_name).exists(client)

def upload_to_gcs(file_path, max_retries=3):
    blob_name = os.path.basename(file_path)
    blob = bucket.blob(blob_name)
    blob.chunk_size = chunk_size  # Set the chunk size for resumable uploads

    create_bucket(BUCKET_NAME)  # Ensure the bucket exists before uploading

    for attempt in range(max_retries):
        try:
            print(f"Uploading {file_path} to {BUCKET_NAME} (Attempt {attempt + 1})... ")
            blob.upload_from_filename(file_path)
            print(f"Uploaded {file_path} to {BUCKET_NAME} successfully.")

            if verify_gcs_upload(blob_name):
                print(f"Verified upload of {file_path} to {BUCKET_NAME}.")
                return
            else:
                print(f"Verification failed for {blob_name}. Retrying...")

        except Exception as e:
            print(f"Error uploading {file_path} to GCS: {e}")
            if attempt < max_retries - 1:
                print("Retrying...")
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                print(f"Failed to upload {file_path} after {max_retries} attempts.")
                raise

        time.sleep(2.55)  # Small delay before the next attempt

    print(f"Failed to upload {file_path} after {max_retries} attempts. Please check your network connection or GCS permissions.")

if __name__ == "__main__":
    create_bucket(BUCKET_NAME)  # Ensure the bucket exists before starting downloads

    with ThreadPoolExecutor(max_workers=4) as executor:
       file_paths = list(executor.map(download_file, month))

    with ThreadPoolExecutor(max_workers=4) as executor:
        executor.map(upload_to_gcs, filter(None, file_paths))

    print("All files downloaded and uploaded to GCS successfully.")
