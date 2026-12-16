"""Download public data, validate it, and publish only aggregates. Python 3.10+."""
from argparse import ArgumentParser
import csv
from datetime import datetime
from decimal import Decimal
from functools import lru_cache
import hashlib
import json
from pathlib import Path
import sqlite3
from urllib.request import urlretrieve

ROOT = Path(__file__).resolve().parent
SOURCES = {
    "appointments.csv": (
        "https://pmc-oa-opendata.s3.amazonaws.com/PMC9680883.1/peerj-cs-08-1147-s001.csv",
        "7dc5a40c152c415c28da6c3fded66d14a56f468d30233f36ce56d609d6425885",
    ),
    "medicaid.csv": (
        "https://realdentalcosts.com/data/medicaid-dental-paid-by-state-2018-2024.csv",
        "848690589d6e2d20150af85052288e135be5c729431f84cdacb1615fe7b57da2",
    ),
}
BENCHMARK_STATES = {"KY", "IN", "OH", "TN", "US"}

def source(directory, name):
    url, expected = SOURCES[name]
    path = directory / name
    if not path.exists():
        staging = path.with_suffix(".download")
        urlretrieve(url, staging)
        staging.replace(path)
    actual = hashlib.sha256(path.read_bytes()).hexdigest()
    if actual != expected:
        raise ValueError(f"{name}: source version changed (SHA-256 {actual}); inspect it before updating the checksum")
    return path

@lru_cache(maxsize=None)
def calendar(value):
    day = datetime.strptime(value, "%d/%m/%Y %H:%M")
    if day.year != 2019:
        raise ValueError("Unexpected appointment year")
    return day.strftime("%Y-%m"), day.weekday()

def attendance(path, db):
    db.execute("""CREATE TABLE appointments (
        month TEXT NOT NULL, weekday INTEGER CHECK(weekday BETWEEN 0 AND 6),
        hour INTEGER CHECK(hour BETWEEN 0 AND 23), minutes INTEGER CHECK(minutes > 0),
        no_show INTEGER CHECK(no_show IN (0,1)), first_exact INTEGER CHECK(first_exact IN (0,1))
    )""")
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        def records():
            for row in reader:
                raw = tuple(row.values())
                first = int(raw not in seen)
                seen.add(raw)
                month, weekday = calendar(row["Appointment Date"])
                hour = int(row["Appointment Time"].split()[-1].split(":")[0])
                yield month, weekday, hour, int(row["appointment Duration"]), 1 - int(row["Attend"]), first
        db.executemany("INSERT INTO appointments VALUES (?,?,?,?,?,?)", records())
    db.executescript((ROOT / "metrics.sql").read_text())
    totals = tuple(db.execute("""SELECT COUNT(*), SUM(no_show), SUM(minutes),
        SUM(minutes*no_show), SUM(1-first_exact) FROM appointments""").fetchone())
    if totals != (196018, 83663, 7054970, 3049845, 39405):
        raise ValueError(f"Attendance control totals did not reconcile: {totals}")
    rows = [dict(r) for r in db.execute("SELECT * FROM schedule_cells ORDER BY basis, month, weekday, hour")]
    for basis, query in (("published", "1=1"), ("distinct source rows", "first_exact=1")):
        published = [r for r in rows if r["basis"] == basis]
        grouped = tuple(sum(r[k] for r in published) for k in ("bookings","no_shows","booked_minutes","no_show_minutes"))
        raw_totals = tuple(db.execute(f"""SELECT COUNT(*), SUM(no_show), SUM(minutes),
            SUM(minutes*no_show) FROM appointments WHERE {query}""").fetchone())
        if grouped != raw_totals:
            raise ValueError(f"SQL grain reconciliation failed: {basis}")
    return rows, totals

def payments(path):
    data, keys = [], set()
    with path.open(encoding="utf-8-sig", newline="") as f:
        for r in csv.DictReader(f):
            if r["state"] not in BENCHMARK_STATES or r["period"] != "2023":
                continue
            key = (r["state"], r["cdt_code"], r["period"])
            if key in keys:
                raise ValueError(f"Duplicate payment benchmark: {key}")
            keys.add(key)
            amount = Decimal(r["paid_per_line_wavg_usd"])
            lines = int(r["claim_lines"])
            if not amount.is_finite() or amount < 0 or lines < 12:
                raise ValueError(f"Invalid benchmark: {key}")
            data.append(dict(state=key[0], code=key[1], period=key[2], service=r["rdc_label"],
                paid=float(amount), lines=lines, quality=r["state_quality_flag"]))
    if {r["state"] for r in data} != BENCHMARK_STATES or not any(r["code"] == "D0120" and r["state"] == "KY" for r in data):
        raise ValueError("Expected benchmark coverage is missing")
    return sorted(data, key=lambda r: (r["code"], r["state"]))

def save_csv(path, rows):
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

def main():
    p = ArgumentParser(description=__doc__)
    p.add_argument("--data-dir", type=Path, default=ROOT / "raw")
    p.add_argument("--out", type=Path, default=ROOT / "reports")
    a = p.parse_args()
    a.data_dir.mkdir(parents=True, exist_ok=True)
    a.out.mkdir(parents=True, exist_ok=True)
    with sqlite3.connect(":memory:") as db:
        db.row_factory = sqlite3.Row
        schedule, totals = attendance(source(a.data_dir, "appointments.csv"), db)
    finance = payments(source(a.data_dir, "medicaid.csv"))
    save_csv(a.out / "attendance_cells.csv", schedule)
    save_csv(a.out / "payment_benchmarks.csv", finance)
    audit = dict(zip(("bookings","no_shows","booked_minutes","no_show_minutes","exact_repeat_rows"),totals))
    (a.out / "audit.json").write_text(json.dumps(audit, indent=2) + "\n")
    payload = json.dumps(dict(schedule_keys=list(schedule[0]), schedule=[list(r.values()) for r in schedule], finance=finance, audit=audit), separators=(",",":")).replace("<","\\u003c")
    template = (ROOT / "dashboard.template.html").read_text(encoding="utf-8")
    (a.out / "dashboard.html").write_text(template.replace("__DATA__", payload), encoding="utf-8")
    print(f"Reconciled {totals[0]:,} appointment rows and {len(finance):,} finance benchmark rows")

if __name__ == "__main__":
    main()
