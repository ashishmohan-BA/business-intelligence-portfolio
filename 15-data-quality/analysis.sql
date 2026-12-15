-- Data Quality & SLA Monitoring
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE events(row_id INTEGER PRIMARY KEY,business_id INTEGER,amount REAL,event_date TEXT);
INSERT INTO events VALUES(1,1,20,'2026-12-14'),(2,1,30,'2026-12-14'),(3,2,-5,'2026-12-01'),(4,NULL,10,'2026-12-14'),(5,3,NULL,'2026-12-13');

CREATE VIEW results AS
WITH rules AS (SELECT 'missing_key' AS rule,COUNT(*) AS failures FROM events WHERE business_id IS NULL UNION ALL SELECT 'duplicate_key',COALESCE(SUM(n-1),0) FROM (SELECT COUNT(*) AS n FROM events WHERE business_id IS NOT NULL GROUP BY business_id HAVING COUNT(*)>1) UNION ALL SELECT 'invalid_amount',COUNT(*) FROM events WHERE amount<0 OR amount IS NULL UNION ALL SELECT 'stale_event',COUNT(*) FROM events WHERE event_date<'2026-12-12') SELECT rule,failures,CASE WHEN failures=0 THEN 'PASS' ELSE 'FAIL' END AS status FROM rules;
