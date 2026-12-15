# Manufacturing OEE & Downtime

**Focus:** Operations / SAP-style data / SQL / BI

## Business question
Measure availability, performance and quality losses by production line.

## Metric definitions
OEE = availability × performance × quality.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 08-manufacturing-oee
````

Expected result: 2 output rows in `outputs/08-manufacturing-oee.csv` (synthetic demonstration, not real business results).

## Dashboard design
Power BI: OEE matrix by line and loss waterfall; sample uses a single ideal cycle rate per line.

## Decision and limitations
Investigate the largest factor losses before optimizing output.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
