# Governed Semantic Model & RLS

**Focus:** Power BI / DAX / access controls

## Business question
Demonstrate regional entitlement filtering and aggregated visibility.

## Metric definitions
Authorized revenue by viewer; unauthorized regions excluded.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 19-semantic-security
````

Expected result: 3 output rows in `outputs/19-semantic-security.csv` (synthetic demonstration, not real business results).

## Dashboard design
Power BI dynamic RLS design with user-region bridge. SQL output is a demonstration, not production authentication.

## Decision and limitations
Use model-level security rather than relying on dashboard filters.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
