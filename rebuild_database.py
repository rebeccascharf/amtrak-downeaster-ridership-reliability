#!/usr/bin/env python3
"""Rebuild Downeaster SQLite database from source CSVs using the stdlib."""
import sqlite3,csv,pathlib
ROOT=pathlib.Path(__file__).resolve().parent
DB=ROOT/"downeaster_analytics.sqlite"
SCHEMA=(ROOT/"sql"/"schema.sql").read_text(encoding="utf-8")
FILES={
"monthly_route_ridership":"monthly_route_ridership.csv",
"nnepra_board_monthly_operating_2026":"nnepra_board_monthly_operating_2026.csv",
"amtrak_maine_station_activity_fy2025":"amtrak_maine_station_activity_fy2025.csv",
"fra_downeaster_quarterly_customer_otp":"fra_downeaster_quarterly_customer_otp.csv",
"amtrak_fy2025_route_reference":"amtrak_fy2025_route_reference.csv"
}
if DB.exists(): DB.unlink()
with sqlite3.connect(DB) as con:
    con.executescript(SCHEMA)
    for table, filename in FILES.items():
        with (ROOT/"data"/filename).open(newline="",encoding="utf-8") as fh:
            rows=list(csv.DictReader(fh))
        if not rows: raise ValueError(f"No records in {filename}")
        keys=list(rows[0])
        names=", ".join('"'+k+'"' for k in keys)
        sql=f'INSERT INTO {table} ({names}) VALUES ({",".join("?" for _ in keys)})'
        con.executemany(sql,[[r[k] for k in keys] for r in rows])
    assert con.execute("SELECT COUNT(*) FROM monthly_route_ridership").fetchone()[0]==34
    assert con.execute("SELECT COUNT(*) FROM v_ridership_source_discrepancy").fetchone()[0]==2
    assert con.execute("SELECT SUM(maine_station_ons_offs) FROM amtrak_maine_station_activity_fy2025").fetchone()[0]==414734
print(f"Built {DB}")
