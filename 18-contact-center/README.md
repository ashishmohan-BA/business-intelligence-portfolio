# Contact Center Performance

**Focus:** SQL / operations / Tableau

## Business question
Locate queues with poor answer rate or high abandonment.

## Metric definitions
Offered calls, answered rate, average speed to answer and abandonment.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 18-contact-center
````

Expected result: 2 output rows in `outputs/18-contact-center.csv` (synthetic demonstration, not real business results).

## Dashboard design
Tableau: queue performance and SLA. Demo defines every nonanswered call as abandoned; production may need separate dispositions.

## Decision and limitations
Adjust staffing and investigate queue bottlenecks.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
