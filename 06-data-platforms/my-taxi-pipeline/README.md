# Module 6: Data Platforms with Bruin and DuckDB

This module covers building an end-to-end data pipeline with [Bruin](https://getbruin.com/docs/bruin/), using DuckDB as the local database and the Bruin MCP server to work with the pipeline through an AI agent.

## What I Built

An NYC taxi pipeline that downloads monthly trip data, cleans it, and produces a daily report.

| Layer | Asset | Type | What it does |
|-------|-------|------|--------------|
| Ingestion | `ingestion.payment_lookup` | seed | Loads a small payment-type lookup table |
| Ingestion | `ingestion.trips` | Python | Downloads monthly taxi parquet files and appends them to DuckDB |
| Staging | `staging.trips` | SQL | Cleans and renames columns from the raw trips table |
| Reports | `reports.trips_report` | SQL | Aggregates the staged data |

Bruin works out the run order from the dependencies between assets, so each asset only runs after the ones it reads from have succeeded. The pipeline also runs quality checks.

## Project Structure
06-data-platforms/
├── README.md
└── my-taxi-pipeline/
    └── pipeline/
        ├── pipeline.yml
        └── assets/
            ├── ingestion/
            │   ├── trips.py
            │   └── payment_lookup.asset.yml
            │   └── payment_lookup.csv
            │   └── requirements.txt
            ├── staging/
            │   └── trips.sql
            └── reports/
                └── trips_report.sql

    NB: `.bruin.yml` is in the repository root and not committed because it contains connections

## How `ingestion.trips` Works

The Python asset reads the date range Bruin gives it through `BRUIN_START_DATE` and `BRUIN_END_DATE`. Then it:

1. Builds a list of `(year, month)` pairs covering that range.
2. Reads the taxi types from `BRUIN_VARS`, defaulting to `green`.
3. Downloads one parquet file per taxi type and month from the NYC TLC CloudFront bucket.
4. Normalizes the pickup and dropoff column names, since green taxis use `lpep_*` and yellow taxis use `tpep_*`.
5. Adds a `taxi_type` column and combines everything with `pd.concat(..., ignore_index=True)`.
6. Returns the DataFrame, which Bruin saves as the `ingestion.trips` table (`materialization: type: table`, `strategy: append`).

## Setup

1. Install the Bruin CLI:

```bash
curl -LsSf https://getbruin.com/install/cli | sh
```

2. Define a DuckDB connection in `.bruin.yml`:

```yaml
default:
  connections:
    duckdb:
      - name: duckdb-default
        path: duckdb.db
```

3. List `pandas`, `requests`, `python-dateutil` and `pyarrow` in `requirements.txt`. Bruin installs them into an isolated environment for Python assets, so I did not need a separate `.venv`.

## Running the Pipeline

Run these from the folder that contains `pipeline.yml`:

```bash
bruin validate
bruin run --start-date 2022-01-01 --end-date 2022-03-31
```

List the tables DuckDB holds:

```bash
bruin query --connection duckdb-default --query "SELECT table_schema, table_name FROM information_schema.tables"
```

## Results

After the run, `staging.trips` held 90 days of data, from 2022-01-01 to 2022-03-31. I got these figures by asking the Copilot agent to query the table:

| Question | Answer |
|----------|--------|
| Day with the most trips | 2022-02-18, with 2,923 trips totaling $41,989.18 |
| Day with the highest total fare | 2022-03-11, with $43,356.14 across 2,886 trips |
| Where the aggregation happens | `reports.trips_report` |

## Using AI with Bruin MCP

MCP (Model Context Protocol) lets an AI agent inspect and run a Bruin project instead of guessing from chat alone.

**Setup**

1. Create the MCP config. The Zoomcamp getting-started page says to put `mcp.json` in the repository root. The lesson and Bruin docs say `.vscode/mcp.json`. I followed that of Bruin docs (`.vscode/mcp.json`).

```json
{
  "servers": {
    "bruin": {
      "type": "stdio",
      "command": "/home/codespace/.local/bin/bruin",
      "args": ["mcp"]
    }
  },
  "inputs": []
}
```

   The `command` uses the Codespaces path to Bruin. On another machine, change it to `bruin` or to the output of `which bruin`.

2. Reload the VS Code window.
3. Open Copilot Chat, switch to **Agent** mode, and check the tools icon to see that the Bruin tools are listed.

**What I asked the agent**

- How many days of data are in the staging table?
- Which day had the highest number of trips and total fare?
- In which asset is the data aggregated?

The agent answered the questions listed in the Results table above.

## Problems I Hit and How I Fixed Them

| Error | Cause | Fix |
|-------|-------|-----|
| `lstat pipeline.yml: no such file or directory` | Ran `bruin validate` from the wrong folder | Run it in the folder with `pipeline.yml`, or pass the folder path |
| `A task with materialization must have a connection defined` | The Python asset had `materialization` but no `connection` | Added `connection: duckdb-default` to the `@bruin` header |
| `UnboundLocalError: ... 'months'` | `months = get_months(...)` was indented inside an `if` block that did not run | Moved it out to the function's base indentation |
| Run passed but the `ingestion.trips` table was missing | The `return` was indented inside `if not dataframes:`, so the function returned `None` | Dedented the `concat` and `return` lines |
| `Referenced column t.pickup_location_id not found` | Raw data uses `PULocationID` and `DOLocationID` | Aliased them in the staging SQL |
| Pylance: `Import "pandas" could not be resolved from source` | The editor interpreter differs from Bruin's environment | Cosmetic. Bruin installs from `requirements.txt` |

## What I Learned

- Bruin organizes work as assets with dependencies, and it builds the run order from them.
- A Python asset only creates a table if its function returns a DataFrame and its header sets `materialization`.
- A silent indentation mistake can produce a run that passes but does nothing.
- Raw data keeps its source column names, so staging is the place to rename them.
- An AI agent connected through MCP can query the pipeline and explain its structure, but I still review what it proposes.

## Notes

- `.bruin.yml` and `*.duckdb` are in `.gitignore`, because they hold local connection details and large, rebuildable data.
- My `.gitignore` rules name specific files instead of using `*.json`, so config files like `mcp.json` can be committed.

## Not Covered
- Bruin Cloud (hosted deployment).