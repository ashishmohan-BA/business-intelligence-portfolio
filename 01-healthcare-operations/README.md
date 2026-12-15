# Healthcare Operations Scorecard

**Focus:** Healthcare BI / Power BI / SQL

## Business question
Identify clinics with low visit completion and poor provider utilization.

## Metric definitions
Visits completed, cancellation rate, production per provider hour; report by clinic.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 01-healthcare-operations
````

Expected result: 2 output rows in `outputs/01-healthcare-operations.csv` (synthetic demonstration, not real business results).

## Dashboard design
Power BI: clinic slicer, completed visits KPI, rate bar chart and production/hour trend. Denominator excludes unused provider hours.

## Decision and limitations
Prioritize sites with high cancellation rates or low productivity.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
