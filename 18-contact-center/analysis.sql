-- Contact Center Performance
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE calls(id INTEGER PRIMARY KEY,queue TEXT,answered INTEGER,wait_seconds INTEGER);
INSERT INTO calls VALUES(1,'Scheduling',1,20),(2,'Scheduling',1,45),(3,'Scheduling',0,90),(4,'Billing',1,10),(5,'Billing',1,15),(6,'Billing',0,60);

CREATE VIEW results AS
SELECT queue,COUNT(*) AS offered,SUM(answered) AS answered,ROUND(100.0*AVG(answered),2) AS answer_pct,ROUND(AVG(CASE WHEN answered=1 THEN wait_seconds END),2) AS avg_speed_to_answer,ROUND(100.0*AVG(answered=0),2) AS abandon_pct FROM calls GROUP BY queue;
