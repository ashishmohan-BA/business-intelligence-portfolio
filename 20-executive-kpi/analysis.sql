-- Executive KPI Narrative & Decision Support
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE kpis(metric TEXT PRIMARY KEY,actual REAL,target REAL,direction TEXT,owner TEXT);
INSERT INTO kpis VALUES('Revenue',92000,100000,'higher','Finance'),('Wait minutes',18,20,'lower','Operations'),('Completion rate',0.91,0.95,'higher','Clinical'),('Refresh failures',3,1,'lower','Data');

CREATE VIEW results AS
SELECT metric,actual,target,owner,ROUND(actual-target,4) AS variance,CASE WHEN (direction='higher' AND actual>=target) OR (direction='lower' AND actual<=target) THEN 'ON_TARGET' ELSE 'REVIEW' END AS status,metric||': actual '||actual||', target '||target||'; owner '||owner AS narrative FROM kpis;
