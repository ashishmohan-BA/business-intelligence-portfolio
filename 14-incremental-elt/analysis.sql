-- Incremental ELT & Late Arriving Data
-- Synthetic data; SQLite 3.25+ (3.33+ recommended).
PRAGMA foreign_keys=ON;
CREATE TABLE target(id INTEGER PRIMARY KEY,amount REAL,updated_at TEXT);
INSERT INTO target VALUES(1,100,'2026-12-01'),(2,200,'2026-12-02');
CREATE TABLE staging(event_id INTEGER PRIMARY KEY,id INTEGER,amount REAL,updated_at TEXT);
INSERT INTO staging VALUES(1,1,120,'2026-12-03'),(2,1,130,'2026-12-04'),(3,2,180,'2026-12-01'),(4,3,300,'2026-12-03');
INSERT INTO target SELECT id,amount,updated_at FROM (SELECT *,ROW_NUMBER() OVER(PARTITION BY id ORDER BY updated_at DESC,event_id DESC) AS rn FROM staging) WHERE rn=1 ON CONFLICT(id) DO UPDATE SET amount=excluded.amount,updated_at=excluded.updated_at WHERE excluded.updated_at>target.updated_at;

CREATE VIEW results AS
SELECT id,amount,updated_at FROM target;
