-- Patient No-Show Risk
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE appointments(id INTEGER PRIMARY KEY,lead_days INTEGER,prior_misses INTEGER,reminder INTEGER,missed INTEGER);
INSERT INTO appointments VALUES(1,2,0,1,0),(2,20,2,0,1),(3,15,1,1,1),(4,1,0,1,0),(5,8,0,0,0),(6,25,3,0,1);

CREATE VIEW results AS
WITH b AS (SELECT CASE WHEN lead_days<=7 THEN '0-7 days' ELSE '8+ days' END AS lead_band,missed,prior_misses FROM appointments) SELECT lead_band,COUNT(*) AS appointments,ROUND(100.0*AVG(missed),2) AS missed_pct,ROUND(AVG(prior_misses),2) AS avg_prior_misses FROM b GROUP BY lead_band;
