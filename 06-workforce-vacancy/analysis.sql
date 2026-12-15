-- Workforce Vacancy & Revenue Exposure
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE vacancies(id INTEGER PRIMARY KEY,site TEXT,role TEXT,days_open INTEGER,daily_capacity_value REAL,impact_factor REAL);
INSERT INTO vacancies VALUES(1,'North','Provider',30,1000,0.7),(2,'North','Assistant',15,300,0.2),(3,'South','Hygiene',20,600,0.5),(4,'South','Assistant',10,300,0.2);

CREATE VIEW results AS
SELECT site,SUM(days_open) AS vacancy_days,ROUND(SUM(days_open*daily_capacity_value*impact_factor),2) AS estimated_exposure,ROUND(SUM(days_open*daily_capacity_value*MIN(1,impact_factor*1.2)),2) AS sensitivity_high FROM vacancies GROUP BY site;
