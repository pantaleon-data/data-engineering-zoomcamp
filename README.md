# Data Engineering Zoomcamp — My Learning Journey

This repository documents my progress through the [DataTalksClub Data Engineering Zoomcamp](https://github.com/DataTalksClub/data-engineering-zoomcamp), a free course on building end-to-end data pipelines.
Each folder holds the code, notes, and lessons learned for one module, including the mistakes I made and how I fixed them.

> **Status:** In progress — currently on Module 07 (Batch Processing).
> **Last updated:** Dec., 2026

## Goals

- Build an end-to-end data pipeline: ingest, orchestrate, store, transform, analyse, process at scale, and stream.
- Understand why each tool exists, not only how to run it.
- Keep a record that a beginner could follow.

## Repository Map

| Folder | Topic | Main tools | Status |
|---|---|---|---|
| [01-docker-postgres](./01-docker-postgres) | Containers and local data ingestion | Docker, Docker Compose, PostgreSQL, Python, pandas | Done |
| [02-terraform](./02-terraform) | Infrastructure as Code on GCP | Terraform, Google Cloud Storage, BigQuery | Done |
| [03-workflow-orchestration](./03-workflow-orchestration) | Scheduled, repeatable pipelines | Kestra, Docker Compose | Done |
| [04-data-warehouse](./04-data-warehouse) | Cloud analytics, partitioning, clustering | BigQuery, SQL | Done |
| [05-analytics-engineering](./05-analytics-engineering) | Data modelling, testing, documentation | dbt, DuckDB | Done |
| [06-data-platforms](./06-data-platforms) | End-to-end pipelines on a single platform | Bruin, DuckDB, Python | Done |
| [07-batch](./07-batch) | Large-scale batch processing | Apache Spark (PySpark), Spark SQL, Parquet | In progress |
| [08-stream](./08-stream) | Real-time data processing | Kafka, Kafka Streams, KSQL, Avro | Planned |

## How the Modules Connect

```text
Source data (NYC taxi trips)
        |
        v
01 Docker + Postgres       -> ingest data locally in containers
        |
        v
02 Terraform               -> create cloud storage and warehouse datasets
        |
        v
03 Workflow orchestration  -> automate extract and load on a schedule
        |
        v
04 Data warehouse          -> query, partition, and cluster in BigQuery
        |
        v
05 Analytics engineering   -> model, test, and document data with dbt
        |
        v
06 Data platforms          -> build the whole pipeline with Bruin
        |
        v
07 Batch processing        -> process large datasets with Spark
        |
        v
08 Streaming               -> handle real-time events with Kafka
```

## A Note on Numbering

The official Zoomcamp repository combines Docker and Terraform into a single first module, so its numbering is one lower than mine from Module 2 onward.
I split them into separate folders to keep each topic focused.

## Dataset

All modules use the **NYC Taxi (TLC) trip records**, mainly green and yellow taxi data.
Raw data files are not committed to this repository because of their size. Each module's README explains how to download them.

## Tech Stack

- **Languages:** Python, SQL, HCL (Terraform)
- **Containers:** Docker, Docker Compose
- **Databases and warehouses:** PostgreSQL, DuckDB, BigQuery
- **Infrastructure:** Terraform, Google Cloud Platform
- **Orchestration:** Kestra
- **Transformation:** dbt, Bruin
- **Batch processing:** Apache Spark (PySpark)
- **Streaming:** Kafka
- **File formats:** CSV, Parquet
- **Tools:** Git Bash, VS Code, Jupyter

## Getting Started

```bash
git clone [https://github.com/pantaleon-data/data-engineering-zoomcamp.git](https://github.com/pantaleon-data/data-engineering-zoomcamp.git)
cd data-engineering-zoomcamp
```

Open the README inside the module you want to explore. Each one lists prerequisites, setup steps, and how to run the code.

## Prerequisites

- Git and a GitHub account
- Docker Desktop (or Docker Engine)
- Python 3.10+
- Java 11 or 17 (only for the Spark module, if running Spark locally)
- A Google Cloud account (for Terraform, BigQuery, and cloud-based exercises)
- A code editor such as VS Code

## Running on a Low-Spec Machine

This repository was built on a low-compute Windows PC, so some choices favour lightweight tools:

- DuckDB and local Parquet files instead of heavy warehouses where possible
- Spark in local mode with limited threads (`local[2]`)
- Separate virtual environments per module to avoid dependency conflicts
- Stopping containers with `docker compose down` after each session

## Security Notes

This repository must never contain:

- Service account JSON keys
- `.env` files with passwords
- Terraform state files (`*.tfstate`)
- Large raw data files
- Virtual environments (`.venv/`)

These are excluded through `.gitignore`.

## Lessons Learned

- Check a file's real format before reading it. A Parquet file saved with a `.csv` extension caused a confusing parser error.
- Keep names consistent across configuration files. A mismatch between `duckdb-default` and `duckdb_default` broke a Bruin pipeline.
- Pin package versions. Incompatible `duckdb`, `pandas`, and `pyarrow` versions caused crashes.
- Build file paths from the script's location, not the current working directory.
- Define explicit schemas in Spark instead of relying on `inferSchema`.
- Containers need volumes, or data is lost when they stop.

## Progress Log

| Date | Milestone |
|---|---|
| Aug. 2026 | Completed Docker and Postgres ingestion |
| Sept. 2026 | Provisioned GCP resources with Terraform |
| Oct. 2026 | Built scheduled workflows |
| Oct. 2026 | Worked with BigQuery partitioning and clustering |
| Nov. 2026 | Completed dbt and DuckDB analytics engineering |
| Nov. 2026 | Built a Bruin pipeline with DuckDB |
| Dec. 2026 | Started Spark batch processing |

## Acknowledgements

Thanks to [DataTalksClub](https://datatalks.club/) and the course instructors for offering this course for free.
