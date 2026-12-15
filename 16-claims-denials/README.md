# Healthcare Claims Denial Analytics

**Focus:** SQL / healthcare revenue / BI

## Business question
Identify denial patterns by payer and reason.

## Metric definitions
Denial rate, denied charges and paid amount.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 16-claims-denials
````

Expected result: 2 output rows in `outputs/16-claims-denials.csv` (synthetic demonstration, not real business results).

## Dashboard design
Tableau payer ranking and denial-reason drill-down; charges are not the same as recoverable revenue.

## Decision and limitations
Investigate high-volume denial reasons and payer-specific workflows.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
