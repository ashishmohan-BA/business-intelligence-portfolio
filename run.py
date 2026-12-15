"""Run the fictional analytics case studies; Python 3.10+, standard library."""
import argparse
import csv
import json
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent

def run(slug, expected):
    with sqlite3.connect(":memory:") as db:
        db.executescript((ROOT / slug / "analysis.sql").read_text(encoding="utf-8"))
        cursor = db.execute("SELECT * FROM results")
        cols = [item[0] for item in cursor.description]
        rows = cursor.fetchall()
        if len(rows) != expected:
            raise AssertionError(f"{slug}: expected {expected} rows, got {len(rows)}")
        if slug == "05-marketing-attribution":
            assert sum(r[3] for r in rows) == 1000, "Last-touch attribution must conserve revenue"
        if slug == "07-source-reconciliation":
            assert {r[-1] for r in rows} == {"MATCH", "VALUE_MISMATCH", "CRM_ONLY", "WAREHOUSE_ONLY", "DUPLICATE"}
        if slug == "14-incremental-elt":
            assert dict((r[0],r[1]) for r in rows) == {1:130,2:200,3:300}
        if slug == "19-semantic-security":
            assert dict((r[0],r[1]) for r in rows) == {"east@example.invalid":400,"west@example.invalid":600,"leader@example.invalid":1000}
        out = ROOT / "outputs" / f"{slug}.csv"
        out.parent.mkdir(exist_ok=True)
        with out.open("w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow(cols)
            writer.writerows(rows)
        print(f"{slug}: {len(rows)} rows -> {out.relative_to(ROOT)}")

if __name__ == "__main__":
    manifest = json.loads((ROOT / "manifest.json").read_text())
    parser = argparse.ArgumentParser()
    parser.add_argument("project", nargs="?", choices=list(manifest), help="omit to run all")
    args = parser.parse_args()
    for slug in ([args.project] if args.project else manifest):
        run(slug, manifest[slug])
