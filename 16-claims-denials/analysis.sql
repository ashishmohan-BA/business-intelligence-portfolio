-- Healthcare Claims Denial Analytics
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE claims(id INTEGER PRIMARY KEY,payer TEXT,status TEXT,reason TEXT,charge REAL,paid REAL);
INSERT INTO claims VALUES(1,'Payer A','Paid',NULL,500,400),(2,'Payer A','Denied','Eligibility',600,0),(3,'Payer A','Denied','Coding',200,0),(4,'Payer B','Paid',NULL,700,600),(5,'Payer B','Denied','Eligibility',300,0),(6,'Payer B','Paid',NULL,400,350);

CREATE VIEW results AS
SELECT payer,COUNT(*) AS claims,SUM(status='Denied') AS denied,ROUND(100.0*AVG(status='Denied'),2) AS denial_pct,SUM(CASE WHEN status='Denied' THEN charge ELSE 0 END) AS denied_charges,SUM(paid) AS paid_amount FROM claims GROUP BY payer;
