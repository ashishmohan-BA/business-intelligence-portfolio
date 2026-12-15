-- Governed Semantic Model & RLS
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE sales(id INTEGER PRIMARY KEY,region TEXT,revenue REAL);
INSERT INTO sales VALUES(1,'East',100),(2,'West',200),(3,'East',300),(4,'West',400);
CREATE TABLE entitlements(viewer TEXT,region TEXT,PRIMARY KEY(viewer,region));
INSERT INTO entitlements VALUES('east@example.invalid','East'),('west@example.invalid','West'),('leader@example.invalid','East'),('leader@example.invalid','West');

CREATE VIEW results AS
SELECT e.viewer,SUM(s.revenue) AS visible_revenue,COUNT(DISTINCT s.region) AS visible_regions FROM entitlements e JOIN sales s USING(region) GROUP BY e.viewer;
