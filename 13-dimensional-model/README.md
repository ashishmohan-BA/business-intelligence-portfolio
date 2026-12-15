# Dimensional Warehouse & dbt Design

**Focus:** SQL / dimensional modeling / dbt

## Business question
Create a conformed star schema for multi-location reporting.

## Metric definitions
Revenue and quantity by location and product category.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 13-dimensional-model
````

Expected result: 4 output rows in `outputs/13-dimensional-model.csv` (synthetic demonstration, not real business results).
The `dbt/` subfolder contains an illustrative model and schema tests; connect a warehouse and stage matching sources before running dbt.

## Dashboard design
Star schema: fact_sales grain = one sale line; dimensions filter facts one-to-many. dbt extension provides model and schema tests.

## Decision and limitations
Provide reusable dimensions and consistent grain across reports.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
