-- Customer Retention & Cohorts
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE orders(id INTEGER PRIMARY KEY,customer_id INTEGER,order_date TEXT);
INSERT INTO orders VALUES(1,1,'2026-09-01'),(2,1,'2026-10-04'),(3,2,'2026-09-10'),(4,3,'2026-10-01'),(5,3,'2026-11-02'),(6,4,'2026-10-15'),(7,1,'2026-11-12');

CREATE VIEW results AS
WITH firsts AS (SELECT customer_id,MIN(substr(order_date,1,7)) AS cohort FROM orders GROUP BY customer_id), activity AS (SELECT DISTINCT o.customer_id,f.cohort,12*(CAST(substr(o.order_date,1,4) AS INTEGER)-CAST(substr(f.cohort,1,4) AS INTEGER))+CAST(substr(o.order_date,6,2) AS INTEGER)-CAST(substr(f.cohort,6,2) AS INTEGER) AS age FROM orders o JOIN firsts f USING(customer_id)),sizes AS (SELECT cohort,COUNT(*) AS n FROM firsts GROUP BY cohort) SELECT a.cohort,a.age AS months_since_acquisition,s.n AS cohort_size,COUNT(*) AS active_customers,ROUND(100.0*COUNT(*)/s.n,2) AS retention_pct FROM activity a JOIN sizes s USING(cohort) GROUP BY a.cohort,a.age,s.n;
