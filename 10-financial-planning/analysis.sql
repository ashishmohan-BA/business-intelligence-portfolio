-- FP&A Budget vs Actual
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE costs(id INTEGER PRIMARY KEY,department TEXT,month TEXT,budget REAL,actual REAL);
INSERT INTO costs VALUES(1,'Operations','2026-10',10000,11000),(2,'Operations','2026-11',12000,11500),(3,'IT','2026-10',8000,7800),(4,'IT','2026-11',8500,9000);

CREATE VIEW results AS
SELECT department,SUM(budget) AS budget,SUM(actual) AS actual,SUM(actual-budget) AS unfavorable_variance,ROUND(100*SUM(actual-budget)/NULLIF(SUM(budget),0),2) AS variance_pct FROM costs GROUP BY department;
