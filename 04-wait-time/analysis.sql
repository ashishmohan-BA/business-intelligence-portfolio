-- Patient Waiting Time Prediction
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE encounters(id INTEGER PRIMARY KEY,shift TEXT,queue_size INTEGER,staff INTEGER,wait_minutes REAL);
INSERT INTO encounters VALUES(1,'AM',5,3,12),(2,'AM',8,2,30),(3,'PM',3,3,7),(4,'PM',9,2,40),(5,'AM',4,4,8),(6,'PM',5,3,15);

CREATE VIEW results AS
SELECT shift,COUNT(*) AS encounters,ROUND(AVG(wait_minutes),2) AS mean_wait,ROUND(100.0*AVG(wait_minutes>20),2) AS over_20_pct,ROUND(AVG(queue_size*1.0/staff),2) AS queue_per_staff FROM encounters GROUP BY shift;
