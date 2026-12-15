# Workforce Vacancy & Revenue Exposure

**Focus:** Workforce analytics / Power BI

## Business question
Estimate operating capacity and revenue at risk from open positions.

## Metric definitions
Vacancy days, assumed daily contribution and estimated exposure.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 06-workforce-vacancy
````

Expected result: 2 output rows in `outputs/06-workforce-vacancy.csv` (synthetic demonstration, not real business results).

## Dashboard design
Power BI: site ranking and scenario sensitivity; input assumptions must be documented.

## Decision and limitations
Prioritize recruiting based on modeled exposure, not observed causal loss.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
