# Inventory & Supply Chain Analytics

**Focus:** SQL / inventory / operations

## Business question
Identify inventory risks using demand and lead time.

## Metric definitions
Days of cover, reorder point and suggested order quantity.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 09-inventory
````

Expected result: 4 output rows in `outputs/09-inventory.csv` (synthetic demonstration, not real business results).

## Dashboard design
Power BI exception table and days-of-cover bands. Zero demand is reported as unknown coverage.

## Decision and limitations
Review reorder recommendations against supplier constraints.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
