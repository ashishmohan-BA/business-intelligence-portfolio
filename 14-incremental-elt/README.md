# Incremental ELT & Late Arriving Data

**Focus:** SQL / pipelines / Fabric concepts

## Business question
Load changed records safely and handle duplicate events.

## Metric definitions
Latest version per record, idempotent upsert and watermark.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 14-incremental-elt
````

Expected result: 3 output rows in `outputs/14-incremental-elt.csv` (synthetic demonstration, not real business results).

## Dashboard design
Fabric/Snowflake implementation mapping: staging, merge, audit and watermark. Local SQLite demo does not require cloud credentials.

## Decision and limitations
Rerun with overlapping windows to catch late arrivals; use ingestion watermark in production.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
