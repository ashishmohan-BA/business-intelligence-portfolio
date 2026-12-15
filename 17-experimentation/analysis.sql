-- A/B Testing & Conversion Analytics
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE experiment(arm TEXT PRIMARY KEY,exposed INTEGER,converted INTEGER);
INSERT INTO experiment VALUES('Control',1000,100),('Treatment',1000,125);

CREATE VIEW results AS
WITH rates AS (SELECT arm,exposed,converted,converted*1.0/exposed AS rate FROM experiment) SELECT t.exposed AS treatment_n,c.exposed AS control_n,c.rate AS control_rate,t.rate AS treatment_rate,ROUND(100*(t.rate-c.rate),2) AS lift_pp,ROUND(100*(t.rate-c.rate)/NULLIF(c.rate,0),2) AS relative_lift_pct FROM rates t CROSS JOIN rates c WHERE t.arm='Treatment' AND c.arm='Control';
