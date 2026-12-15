# Data Quality & SLA Monitoring

**Focus:** SQL / governance / observability

## Business question
Detect freshness, completeness, uniqueness and validity failures.

## Metric definitions
Rule-level failures and pass/fail status.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 15-data-quality
````

Expected result: 4 output rows in `outputs/15-data-quality.csv` (synthetic demonstration, not real business results).

## Dashboard design
Quality scorecard by rule, owner and SLA; production alerting would track rule history and source freshness separately.

## Decision and limitations
Block unreliable reporting and assign issues to owners.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
