# 04 — Data Warehousing with BigQuery

## Purpose

Learn how a cloud data warehouse stores and queries large datasets, and how to make queries faster and cheaper with partitioning and clustering.

## What I Learned

- OLTP vs OLAP
- What a data warehouse is
- BigQuery basics: projects, datasets, tables
- External tables vs native (materialized) tables
- Partitioning and clustering for performance and cost
- Reading query cost and bytes processed
- Loading Parquet or CSV data from GCS into BigQuery

## Folder Contents

```text
04-data-warehousing/
├── README.md
├── load_taxi_data.py
├── ml.sql
├── partition_cluster.sql
└── web_to_gcs_with_progress_bar.py
```

## Architecture

```text
GCS bucket (raw taxi files)
        |
        v
External table     -> data stays in GCS
        |
        v
Native table       -> data stored in BigQuery
        |
        v
Partitioned table  -> split by date
        |
        v
Partitioned + clustered table -> sorted within partitions
```

## Key Concepts

| Concept | Meaning |
|---|---|
| Dataset | A container for tables inside a project |
| External table | Table that reads files stored outside BigQuery |
| Native table | Table whose data is stored inside BigQuery |
| Partitioning | Splitting a table into segments, often by date |
| Clustering | Sorting data by chosen columns within a table or partition |
| Bytes processed | Amount of data scanned; this drives query cost |

## Partitioning vs Clustering

| Feature | Partitioning | Clustering |
|---|---|---|
| Based on | One date or integer column | Up to several columns |
| Effect | Skips whole partitions | Reduces data scanned inside the table |
| Best for | Filtering by date | Filtering or grouping by high-cardinality columns |
| Cost estimate | Known before the query runs | Estimated only after |

## Cost Habits

- Select only the columns you need instead of `SELECT *`.
- Filter on the partition column.
- Check the "bytes processed" estimate before running.
- Delete tables and datasets you no longer need.

## Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| Billing issue | Billing not enabled | Resolve billing before running |
| Query scans too much data | No partition filter | Added a date filter |
| Schema mismatch on load | Column types differ between files | Defined the schema explicitly |

## Next
[05-analytics-engineering](https://www.github.com/pantaleon-data/data-engineering-zoomcamp/blob/main/05-analytics-engineering/README.md)