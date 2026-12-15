-- Manufacturing OEE & Downtime
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE shifts(id INTEGER PRIMARY KEY,line TEXT,planned_min REAL,run_min REAL,total_units INTEGER,good_units INTEGER,ideal_cycle_min REAL);
INSERT INTO shifts VALUES(1,'Line A',480,420,800,760,0.5),(2,'Line A',480,400,700,680,0.5),(3,'Line B',480,450,850,825,0.5),(4,'Line B',480,430,810,800,0.5);

CREATE VIEW results AS
WITH x AS (SELECT line,SUM(planned_min) AS planned,SUM(run_min) AS runtime,SUM(total_units*ideal_cycle_min) AS ideal,SUM(total_units) AS total,SUM(good_units) AS good,SUM(good_units*ideal_cycle_min) AS good_ideal FROM shifts GROUP BY line) SELECT line,ROUND(100*runtime/NULLIF(planned,0),2) AS availability_pct,ROUND(100*ideal/NULLIF(runtime,0),2) AS performance_pct,ROUND(100.0*good/NULLIF(total,0),2) AS quality_pct,ROUND(100*good_ideal/NULLIF(planned,0),2) AS oee_pct FROM x;
