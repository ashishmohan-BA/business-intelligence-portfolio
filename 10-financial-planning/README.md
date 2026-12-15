# FP&A Budget vs Actual

**Focus:** SQL / DAX / financial analysis

## Business question
Track cost variances and separate favorable from unfavorable outcomes.

## Metric definitions
Budget, actual, variance and variance percentage by department.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 10-financial-planning
````

Expected result: 2 output rows in `outputs/10-financial-planning.csv` (synthetic demonstration, not real business results).

## Dashboard design
Power BI: variance waterfall, monthly trend and drill-through. Positive variance is unfavorable for costs.

## Decision and limitations
Investigate material overspend and forecast impact.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
