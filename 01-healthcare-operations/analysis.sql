-- Healthcare Operations Scorecard
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE visits(id INTEGER PRIMARY KEY,clinic TEXT,status TEXT,production REAL,provider_hours REAL);
INSERT INTO visits VALUES(1,'North','Completed',450,1.0),(2,'North','Cancelled',0,0),(3,'North','Completed',300,0.75),(4,'South','Completed',620,1.25),(5,'South','Completed',280,0.5),(6,'South','No-show',0,0);

CREATE VIEW results AS
SELECT clinic, COUNT(*) AS scheduled, SUM(status='Completed') AS completed, ROUND(100.0*SUM(status!='Completed')/COUNT(*),2) AS noncompletion_pct, ROUND(SUM(production)/NULLIF(SUM(provider_hours),0),2) AS production_per_hour FROM visits GROUP BY clinic;
