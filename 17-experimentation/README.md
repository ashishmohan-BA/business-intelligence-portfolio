# A/B Testing & Conversion Analytics

**Focus:** SQL / statistics / Python

## Business question
Evaluate whether a randomized campaign changes conversion.

## Metric definitions
Conversion rate, absolute lift and two-proportion uncertainty.

## Approach
1. Load fictional input rows into an in-memory SQLite database.
2. Transform and aggregate at the grain defined in `analysis.sql`.
3. Export the result view to CSV and validate expected output row count.
4. Review the output and document an operational decision.

## Reproduce
From repository root:

```sh
python run.py 17-experimentation
````

Expected result: 1 output rows in `outputs/17-experimentation.csv` (synthetic demonstration, not real business results).
Run `python 17-experimentation/significance.py` for the uncertainty calculation.

## Dashboard design
BI: control/treatment conversion comparison with confidence interval; Python extension calculates a two-sided test.

## Decision and limitations
Use confidence intervals and sample size before declaring a winner.

All input data are fictional. This is a compact reproducible portfolio demonstration, not production deployment or a finished native dashboard.
