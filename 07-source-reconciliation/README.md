# CRM vs Warehouse Reconciliation

**Focus:** SQL / data quality / ETL

## Business question
Detect missing records, mismatched amounts and source duplicates.

## Metric definitions
Per-key reconciliation status and amount differences.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 07-source-reconciliation
````

Expected result: 5 output rows in `outputs/07-source-reconciliation.csv` (synthetic demonstration, not real business results).

## Dashboard design
Export exception detail and build counts by status; duplicates take precedence.

## Decision and limitations
Send exceptions to data owners and rerun after upstream fixes.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
