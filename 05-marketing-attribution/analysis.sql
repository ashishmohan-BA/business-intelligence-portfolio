-- Marketing ROI & Multi-Touch Attribution
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE conversions(id INTEGER PRIMARY KEY,revenue REAL);
INSERT INTO conversions VALUES(1,500),(2,300),(3,200);
CREATE TABLE touches(id INTEGER PRIMARY KEY,conversion_id INTEGER,channel TEXT,touch_date TEXT);
INSERT INTO touches VALUES(1,1,'Email','2026-11-01'),(2,1,'Search','2026-11-02'),(3,2,'Email','2026-11-01'),(4,2,'Email','2026-11-03'),(5,3,'Search','2026-11-02');
CREATE TABLE spend(channel TEXT PRIMARY KEY,cost REAL);
INSERT INTO spend VALUES('Email',100),('Search',200);

CREATE VIEW results AS
WITH ranked AS (SELECT t.*,ROW_NUMBER() OVER(PARTITION BY conversion_id ORDER BY touch_date DESC,id DESC) AS last_rank,ROW_NUMBER() OVER(PARTITION BY conversion_id ORDER BY touch_date,id) AS first_rank FROM touches t), a AS (SELECT channel,SUM(CASE WHEN last_rank=1 THEN c.revenue ELSE 0 END) AS last_revenue,SUM(CASE WHEN first_rank=1 THEN c.revenue ELSE 0 END) AS first_revenue,SUM(last_rank=1) AS conversions FROM ranked JOIN conversions c ON c.id=ranked.conversion_id GROUP BY channel) SELECT s.channel,COALESCE(a.conversions,0) AS conversions,COALESCE(a.first_revenue,0) AS first_touch_revenue,COALESCE(a.last_revenue,0) AS last_touch_revenue,ROUND(COALESCE(a.last_revenue,0)/NULLIF(s.cost,0),2) AS roas FROM spend s LEFT JOIN a ON a.channel=s.channel;
