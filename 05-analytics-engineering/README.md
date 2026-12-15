# Module 05: Analytics Engineering (dbt + DuckDB)

## What I built
A dbt project (`taxi_rides_ny`) that transforms NYC yellow and green taxi
trips (January–March) into an analytics-ready fact table, using DuckDB.

## Project structure
| Layer | Models | Materialization |
|---|---|---|
| Sources | `raw_data.green_tripdata`, `raw_data.yellow_tripdata` | n/a |
| Staging | `stg_green_tripdata`, `stg_yellow_tripdata` | view |
| Intermediate | `int_trips_unioned` | view |
| Marts | `dim_zones`, `fct_trips` | table |

Seed: `taxi_zone_lookup.csv`

## How it works
1. An ingestion script loads Parquet files into DuckDB (`prod` schema).
2. Staging models rename columns and cast types.
3. The intermediate model unions green and yellow trips and generates a `trip_id`.
4. `fct_trips` removes duplicates and joins pickup and dropoff zones.

## How to run
```bash
cd 05-analytics-engineering
uv sync
source .venv/bin/activate
cd taxi_rides_ny
dbt seed
dbt build
```

## Linrage Graph
![](taxi_rides_ny/images/codespace_dbt_lineage_graph.png)

## Problems I solved
- Codespace disk full
- YAML test indentation errors

## Notes
The `.duckdb` file is not committed (over GitHub's 100 MB limit).
Recreate it by running the ingestion script.