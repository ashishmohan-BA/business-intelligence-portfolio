-- Inventory & Supply Chain Analytics
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE inventory(sku TEXT PRIMARY KEY,on_hand INTEGER,daily_demand REAL,lead_days INTEGER,safety_stock INTEGER);
INSERT INTO inventory VALUES('A',120,20,5,30),('B',60,5,7,10),('C',20,8,4,12),('D',80,0,3,10);

CREATE VIEW results AS
SELECT sku,on_hand,ROUND(on_hand/NULLIF(daily_demand,0),2) AS days_cover,ROUND(daily_demand*lead_days+safety_stock,2) AS reorder_point,MAX(0,ROUND(daily_demand*lead_days+safety_stock-on_hand,2)) AS suggested_order FROM inventory;
