# Customer Retention & Cohorts

**Focus:** SQL / cohort analysis / Tableau

## Business question
Measure repeat behavior by acquisition cohort.

## Metric definitions
Cohort size and active customers by months since acquisition.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 11-retention-cohort
````

Expected result: 5 output rows in `outputs/11-retention-cohort.csv` (synthetic demonstration, not real business results).

## Dashboard design
Tableau cohort heatmap. Missing cohort-age combinations are not automatically zero; add a calendar scaffold for full production reporting.

## Decision and limitations
Compare like-for-like cohort ages, accounting for incomplete observation periods.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
