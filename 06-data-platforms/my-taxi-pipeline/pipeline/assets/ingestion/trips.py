"""@bruin
name: ingestion.trips
type: python
image: python:3.11
connection: duckdb-default

materialization:
  type: table
  strategy: append

columns:
  - name: pickup_datetime
    type: timestamp
    description: "When the meter was engaged"
  - name: dropoff_datetime
    type: timestamp
    description: "When the meter was diengaged"
@bruin"""

import os
import json
from datetime import datetime

import pandas as pd

def get_months(start_date: str, end_date: str):
  start = datetime.strptime(start_date, "%Y-%m-%d")
  end = datetime.strptime(end_date, "%Y-%m-%d")

  months = []

  current = datetime(start.year, start.month, 1)

  while current <= end:
    months.append((current.year, current.month))

    if current.month == 12:
      current = datetime(current.year +1, 1, 1)
    else:
      current = datetime(current.year, current.month + 1, 1)
  
  return months

def materialize():
  start_date = os.environ["BRUIN_START_DATE"]
  end_date = os.environ["BRUIN_END_DATE"]

  variables = json.loads(os.environ.get("BRUIN_VARS", "{}"))
  taxi_types = variables.get("taxi_type", ["green"])

  if isinstance(taxi_types, str):
    taxi_types = [taxi_types]

  months = get_months(start_date, end_date)

  dataframes = []

  for taxi_type in taxi_types:
    for year, month in months:
      url = (
        "https://d37ci6vzurychx.cloudfront.net/trip-data/"
        f"{taxi_type}_tripdata_{year}-{month:02d}.parquet"
      )
      print(f"Downloading: {url}")
      
      df = pd.read_parquet(url, engine="pyarrow")

      df["pickup_datetime"] = pd.to_datetime(
        df["lpep_pickup_datetime"]
        if "lpep_pickup_datetime" in df.columns
        else df["tpep_pickup_datetime"]
      )

      df["dropoff_datetime"] = pd.to_datetime(
        df["lpep_dropoff_datetime"]
        if "lpep_dropoff_datetime" in df.columns
        else df["tpep_dropoff_datetime"]
      )

      df["taxi_type"] = taxi_type

      dataframes.append(df)

  if not dataframes:
    raise ValueError("No trip data was downloaded")

  final_dataframe = pd.concat(dataframes, ignore_index=True)

  print("DEBUG - Dataframe Shape: ", final_dataframe.shape)
  print("DEBUG - Dataframe Columns: ", final_dataframe.columns)
  print("DEBUG - First Five Rows: ", final_dataframe.head())

  return final_dataframe