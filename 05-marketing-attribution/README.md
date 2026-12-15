# Marketing ROI & Multi-Touch Attribution

**Focus:** SQL / ETL / attribution

## Business question
Prevent duplicate revenue when an appointment has multiple marketing touches.

## Metric definitions
First/last-touch attributed revenue, distinct conversions and ROAS.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 05-marketing-attribution
````

Expected result: 2 output rows in `outputs/05-marketing-attribution.csv` (synthetic demonstration, not real business results).

## Dashboard design
Power BI: channel attribution comparison and ROAS. ROAS is revenue/spend, not profit ROI.

## Decision and limitations
Compare channel performance without claiming causal lift.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
