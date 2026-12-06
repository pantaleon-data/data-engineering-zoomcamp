import os
import requests
import pandas as pd
import pyarrow as pa
import pyarrow.parquet as pq
from google.cloud import storage
import gzip
from dotenv import load_dotenv
from tqdm import tqdm

load_dotenv()
init_url = "https://github.com/DataTalksClub/nyc-tlc-data/releases/download/"
BUCKET = os.environ.get("GCP_GCS_BUCKET", "dtc-data-lake-bucketname")

def download_with_progress(url: str, local_path: str, desc: str = "Downloading"):
    with requests.get(url, stream=True) as r:
        r.raise_for_status()
        total_size = int(r.headers.get('content-length', 0))
        with open(local_path, 'wb') as f, tqdm(
            desc=desc,
            total=total_size,
            unit='B',
            unit_scale=True,
            unit_divisor=1024,
        ) as bar:
            for chunk in r.iter_content(chunk_size=8192):
                if not chunk:
                    continue
                size = f.write(chunk)
                bar.update(size)