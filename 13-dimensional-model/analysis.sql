-- Dimensional Warehouse & dbt Design
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE dim_location(location_key INTEGER PRIMARY KEY,region TEXT);
INSERT INTO dim_location VALUES(1,'East'),(2,'West');
CREATE TABLE dim_product(product_key INTEGER PRIMARY KEY,category TEXT);
INSERT INTO dim_product VALUES(1,'Service'),(2,'Retail');
CREATE TABLE fact_sales(sale_id INTEGER PRIMARY KEY,location_key INTEGER REFERENCES dim_location,product_key INTEGER REFERENCES dim_product,quantity INTEGER,revenue REAL);
INSERT INTO fact_sales VALUES(1,1,1,2,200),(2,1,2,1,40),(3,2,1,3,300),(4,2,2,2,80);

CREATE VIEW results AS
SELECT l.region,p.category,SUM(f.quantity) AS units,SUM(f.revenue) AS revenue FROM fact_sales f JOIN dim_location l USING(location_key) JOIN dim_product p USING(product_key) GROUP BY l.region,p.category;
