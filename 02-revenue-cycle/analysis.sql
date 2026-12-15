-- Dental Revenue Cycle & Aging
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE ledger(id INTEGER PRIMARY KEY,clinic TEXT,service_date TEXT,charge REAL,adjustment REAL,payment REAL);
INSERT INTO ledger VALUES(1,'North','2026-09-01',900,100,600),(2,'North','2026-11-10',400,40,360),(3,'South','2026-12-01',700,70,100),(4,'South','2026-08-01',500,50,0);

CREATE VIEW results AS
WITH a AS (SELECT *,charge-adjustment-payment AS balance,CAST(julianday('2026-12-15')-julianday(service_date) AS INTEGER) AS age FROM ledger) SELECT clinic, SUM(charge-adjustment) AS net_production,SUM(payment) AS collections,SUM(balance) AS outstanding,SUM(CASE WHEN age>90 THEN balance ELSE 0 END) AS balance_over_90 FROM a GROUP BY clinic;
