# Sales Forecast & Baseline Backtest

**Focus:** SQL / forecasting / Python

## Business question
Assess a simple rolling forecast against historical revenue.

## Metric definitions
Trailing three-period mean and historical absolute error.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 12-sales-forecast
````

Expected result: 4 output rows in `outputs/12-sales-forecast.csv` (synthetic demonstration, not real business results).

## Dashboard design
Line chart: actual versus historical forecast; no future leakage. MAE is the average absolute error.

## Decision and limitations
Use forecast error to decide whether a more complex model is justified.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
