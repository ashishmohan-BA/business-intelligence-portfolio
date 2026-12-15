-- CRM vs Warehouse Reconciliation
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE crm(id INTEGER,amount REAL);
INSERT INTO crm VALUES(1,100),(2,200),(3,300),(5,500),(5,500);
CREATE TABLE warehouse(id INTEGER,amount REAL);
INSERT INTO warehouse VALUES(1,100),(2,210),(4,400),(5,500);

CREATE VIEW results AS
WITH a AS (SELECT id,COUNT(*) AS n,MAX(amount) AS amount FROM crm GROUP BY id),b AS (SELECT id,COUNT(*) AS n,MAX(amount) AS amount FROM warehouse GROUP BY id),keys AS (SELECT id FROM a UNION SELECT id FROM b) SELECT k.id,a.n AS crm_count,b.n AS warehouse_count,a.amount AS crm_amount,b.amount AS warehouse_amount,CASE WHEN COALESCE(a.n,0)>1 OR COALESCE(b.n,0)>1 THEN 'DUPLICATE' WHEN a.id IS NULL THEN 'WAREHOUSE_ONLY' WHEN b.id IS NULL THEN 'CRM_ONLY' WHEN ABS(a.amount-b.amount)>0.005 THEN 'VALUE_MISMATCH' ELSE 'MATCH' END AS status FROM keys k LEFT JOIN a ON a.id=k.id LEFT JOIN b ON b.id=k.id;
