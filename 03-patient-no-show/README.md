# Patient No-Show Risk

**Focus:** Python / machine learning / SQL

## Business question
Estimate missed-appointment risk and target reminders.

## Metric definitions
Historical missed-visit rate by lead-time band; predictive classification extension.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 03-patient-no-show
````

Expected result: 2 output rows in `outputs/03-patient-no-show.csv` (synthetic demonstration, not real business results).
Optional: install `scikit-learn` and run `python 03-patient-no-show/model.py` from the portfolio root.

## Dashboard design
Power BI risk-band bar chart. The Python extension uses held-out synthetic observations, not clinical validation.

## Decision and limitations
Target voluntary reminders and evaluate fairness; never deny care based on a score.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
