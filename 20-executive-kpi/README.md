# Executive KPI Narrative & Decision Support

**Focus:** SQL / BI automation / governed analytics

## Business question
Produce reliable executive summaries from governed KPI definitions.

## Metric definitions
Actual, target, variance and status; deterministic narrative.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 20-executive-kpi
````

Expected result: 4 output rows in `outputs/20-executive-kpi.csv` (synthetic demonstration, not real business results).

## Dashboard design
Executive scorecard plus deterministic text. Optional future LLM narrative must use validated metric values; no AI integration is claimed.

## Decision and limitations
Escalate off-target KPIs with metric owners and follow-up dates.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
