# Dental Revenue Cycle & Aging

**Focus:** Healthcare finance / SQL / Tableau

## Business question
Determine outstanding receivables and aging exposure.

## Metric definitions
Net production, collections, outstanding balance and aging buckets at a fixed reporting date.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 02-revenue-cycle
````

Expected result: 2 output rows in `outputs/02-revenue-cycle.csv` (synthetic demonstration, not real business results).

## Dashboard design
Tableau: aging stacked bars, clinic filter, outstanding balance and collections ratio. Aging uses service date for this demo, not payer-specific due date.

## Decision and limitations
Follow up on older balances first; reconcile adjustments before escalation.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
