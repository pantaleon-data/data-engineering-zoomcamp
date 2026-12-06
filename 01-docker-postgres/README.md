# 01 — Docker and Postgres

## Purpose

Learn how to run software in containers and use them to build a local data ingestion pipeline.
By the end, NYC taxi data is loaded from a file into a PostgreSQL database running in Docker.

## What I Learned

- What a container is and how it differs from a virtual machine
- Images vs containers
- Writing a `Dockerfile`
- Running PostgreSQL in a container
- Persisting data with volumes
- Connecting containers through a network
- Defining multiple services with Docker Compose
- Loading data into Postgres with Python (pandas and SQLAlchemy)
- Reading data in chunks to avoid memory problems
- Querying data with SQL

## Folder Contents

```text
01-docker-postgres/
├── README.md
├── Dockerfile
├── docker-compose.yaml
├── ingest_taxi_data.py
├── ingest_zones_data.py
├── taxi_data.ipynb
├── zones_data.ipynb
└── sql_refresher.md
```

| File | Purpose |
|---|---|
| `Dockerfile` | Builds the image that runs the ingestion script |
| `docker-compose.yaml` | Starts Postgres and [pgAdmin] together |
| `ingest_data.py` | Downloads data, splits it into chunks, loads it into Postgres |
| `sql/` | Practice queries |

## Architecture

```text
Taxi data file (CSV)
        |
        v
Python ingestion container
        |
        v
PostgreSQL container  <---- pgAdmin container
        |
        v
Docker volume (persistent storage)
```

## How to Run

1. Start the database:

```bash
docker compose up -d
```

2. Run the dockerized pipeline with:

ingest taxi trips data
```bash
docker run -it --rm \
  --network=01-docker-postgres_default \
  taxi_ingest:v001 \
  python ingest_data.py \
  --pg-user=root \
  --pg-pass=root \
  --pg-host=pgdatabase \
  --pg-port=5432 \
  --pg-db=ny_taxi \
  --target-table=yellow_taxi_trips_2021_1 \
  --year=2021 \
  --month=1 \
  --chunksize=100000
  ```

ingest zones data
```bash
docker run -it --rm \
  --network=01-docker-postgres_default \
  taxi_ingest:v001 \
  python ingest_data2.py \
  --target-table=zones \
  --pg-user=root \
  --pg-pass=root \
  --pg-host=pgdatabase \
  --pg-port=5432 \
  --pg-db=ny_taxi
```

3. Check the data:

```bash
docker ps
```

4. Stop everything:

```bash
docker compose down
```

## Key Concepts

| Concept | Meaning |
|---|---|
| Image | A read-only template used to create containers |
| Container | A running instance of an image |
| Volume | Storage that survives after a container stops |
| Network | Lets containers find each other by service name |
| Port mapping | Connects a container port to your computer, for example `5432:5432` |
| Chunking | Loading a large file in small pieces |

## Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| Port already in use | Another Postgres instance on 5432 | Changed host port or stopped the other service |
| Connection refused | Wrong host name | Used the service name inside Docker networks |
| Parser or format error | File type did not match its extension | Checked the real file format before reading it |

## Useful Commands

```bash
docker ps                  # list running containers
docker ps -a               # list all containers
docker images              # list images
docker logs <container>    # view logs
docker compose up -d       # start services in the background
docker compose down        # stop and remove services
docker system prune        # clean unused resources
```

## Next

The next module, [02-terraform](https://github.com/pantaleon-data/data-engineering-zoomcamp/blob/main/02-terraform/README.md), creates the cloud resources used later.
