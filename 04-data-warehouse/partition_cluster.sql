-- create and external table referencing files in gcs
CREATE OR REPLACE EXTERNAL TABLE `taxi-rides-ny.nytaxi.external_yellow_tripdata`
OPTIONS (
    format = 'CSV',
    uris = [
        'gs://ny-tlc/trip data/yellow_tripdata_2020-*.csv',
        'gs://ny-tlc/trip data/yellow_tripdata_2020-*.csv',
    ]
);

-- preview data from the external table
SELECT *
FROM `taxi-rides-ny.nytaxi.external_yellow_tripdata`
LIMIT 10;

-- creating a non-partitioned table for later comparisons
CREATE OR REPLACE TABLE `taxi-rides-ny.nytaxi.external_yellow_non_partitioned`
SELECt *
FROM `taxi-rides-ny.nytaxi.external_yellow_tripdata`;

-- creating a partitioned table
CREATE OR REPLACE TABLE `taxi-rides-ny.nytaxi.external_yellow_partitioned`
PARTITION BY DATE(tpep_pickup_datetime) AS
SELECT *
FROM `taxi-rides-ny.nytaxi.external_yellow_tripdata`;

-- comparing non-partitioned and partitioned
-- scans ~1.6gb of data
SELECT DISTINCT(VendorID)
FROM `taxi-rides-ny.nytaxi.external_yellow_non_partitioned`
WHERE DATE(tpep_pickup_datetime) BETWEEN '2019-06-01' AND '2019-06-30';

-- scans ~106mb of data
SELECT DISTINCT(VendorID)
FROM `taxi-rides-ny.nytaxi.external_yellow_partitioned`
WHERE DATE(tpep_pickup_datetime) BETWEEN '2019-06-01' AND '2019-06-30';

-- inspecting data partitions
SELECT
    table_name,
    partition_id,
    total_rows
FROM `nytaxi.INFORMATION_SCHEMA_PARTITIONS`
WHERE table_name = 'yellow_partitoned'
ORDER BY total_rows;

-- creating a partition and a cluster table
CREATE OR REPLACE TABLE `taxi-rides-ny.nytaxi.yellow_partition_cluster`
PARTITION BY DATE(tpep_pickup_datetime)
CLUSTER BY VendorID AS
SELECT *
FROM `taxi-rides-ny.nytaxi.external_yellow_tripdata`;

-- scans ~1.1gb of data
SELECT COUnt(*) AS trips
FROM `taxi-rides-ny.nytaxi.yellow_non_partitioned`
WHERE DATE(tpep_pickup_datetime) BETWEEN '2019-06-01' AND '2019-06-30'
    AND VendorID=1;

-- scans ~865mb of data
SELECT COUNT(*) AS trips
FROM `taxi-rides-ny.nytaxi.yellow_partition_cluster`
WHERE DATE(tpep_pickup_datetime) BETWEEN '2019-06-01' AND '2019-06-30'
    AND VendorID=1;