# 03 — Workflow Orchestration

## Purpose

Move from running scripts by hand to building automated, repeatable pipelines.
This module covers scheduling, retries, and backfills with [Kestra].

## What I Learned

- What workflow orchestration is, and why a script alone is not enough
- Flows, tasks, inputs, variables, and triggers
- Running the orchestrator with Docker Compose
- Building an ETL pipeline: extract, transform, load
- Scheduling pipelines and backfilling past data
- Loading data into Postgres and into GCS and BigQuery
- Passing outputs between tasks

## Folder Contents

```text
03-workflow-orchestration/
├── README.md
├── docker-compose.yml
├── flows/
│   ├── gcp_kv_setup.yaml
│   ├── gcp.kv.yaml
│   ├── [03_postgres_taxi_scheduled.yaml]
│   └── [04_gcp_taxi.yaml]
└── notes/
```

[Adjust this tree to match your real files.]

## Architecture

```text
Orchestrator (scheduler + UI)
        |
        +--> Extract: download taxi CSV
        +--> Transform: clean and add columns
        +--> Load: Postgres  or  GCS -> BigQuery
```

In the Zoomcamp, the orchestrator runs through Docker Compose with one container for the Kestra server and one for its Postgres database. [1338][1343]

## How to Run

1. Start the platform:

```bash
docker compose up -d
```

2. Open the UI at `http://localhost:8080`.
3. Import or create the flows from `flows/`.
4. Execute a flow manually, then attach a schedule trigger.
5. Stop it when finished:

```bash
docker compose down
```

## Key Concepts

| Concept | Meaning |
|---|---|
| Flow | A pipeline definition (here, a YAML file) |
| Task | One step inside a flow |
| Trigger | What starts a flow: a schedule or an event |
| Input | A parameter given at run time |
| Backfill | Running a schedule for past dates |
| Idempotency | Running twice gives the same result, with no duplicates |
| Retry | Automatically repeating a failed task |

## Why Orchestrate?

A manual script cannot:

- Run on a schedule
- Retry when a step fails
- Show which step failed
- Re-run for historical dates safely

An orchestrator provides all of these.

## Problems and Fixes

| Problem | Cause | Fix |
|---|---|---|
| [Flow fails at download] | [Wrong file URL or name] | [Corrected the template variable] |
| [Duplicate rows after re-run] | [Load was not idempotent] | [Used a staging table plus a merge] |
| [Cloud tasks fail] | [No valid GCP credentials or billing] | [Deferred the GCP flows] |

## Secrets

Credentials such as GCP keys and database passwords belong in the orchestrator's secret store or a local `.env` file, never in flow files committed to Git.

## Next

Loaded data is analysed in [04-data-warehousing](/workspaces/Data-Engineering-Zoomcamp/04-data-warehouse).