# Patient Waiting Time Prediction

**Focus:** Python / regression / healthcare

## Business question
Identify operational factors linked to long patient waits.

## Metric definitions
Mean wait minutes and percentage exceeding 20 minutes; regression extension.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 04-wait-time
````

Expected result: 2 output rows in `outputs/04-wait-time.csv` (synthetic demonstration, not real business results).
Optional: install `scikit-learn` and run `python 04-wait-time/model.py` from the portfolio root.

## Dashboard design
Tableau: shift comparison, wait threshold and scatterplot of queue per staff versus wait.

## Decision and limitations
Staff peak periods and test changes prospectively.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
