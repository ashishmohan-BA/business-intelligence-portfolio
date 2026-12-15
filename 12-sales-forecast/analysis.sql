-- Sales Forecast & Baseline Backtest
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE sales(month TEXT PRIMARY KEY,revenue REAL);
INSERT INTO sales VALUES('2026-05',100),('2026-06',120),('2026-07',110),('2026-08',140),('2026-09',130),('2026-10',160),('2026-11',155);

CREATE VIEW results AS
WITH f AS (SELECT month,revenue,AVG(revenue) OVER(ORDER BY month ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING) AS forecast,COUNT(*) OVER(ORDER BY month ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING) AS history FROM sales) SELECT month,revenue,ROUND(forecast,2) AS forecast,ROUND(ABS(revenue-forecast),2) AS absolute_error FROM f WHERE history=3;
