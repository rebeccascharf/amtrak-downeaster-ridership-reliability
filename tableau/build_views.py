"""Rebuild two independent Tableau extracts from the checked-in source snapshot."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent


def read(path):
    with (HERE / path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def write(name, rows):
    with (HERE / name).open("w", encoding="utf-8", newline="") as f:
        out = csv.DictWriter(f, fieldnames=rows[0])
        out.writeheader()
        out.writerows(rows)


def work_period():
    history = read("Downeaster.csv")
    monthly = {row["MonthStart"]: row for row in history}
    assert len(monthly) == len(history)
    rows = []
    for m in range(4, 8):
        a, b = [monthly[f"{year}-{m:02}-01"] for year in (2024, 2025)]
        delta = lambda field: int(b[field]) - int(a[field])
        rows.append({
            "Month": f"{m:02} {a['MonthName']}",
            "Rides change": delta("BoardRides"),
            "Trains change": delta("Trains"),
            "Revenue change": delta("TicketUSD"),
            "On time change pp": round(100*(float(b["CustomerOTP"])-float(a["CustomerOTP"]))),
            "Rides per train change": round(int(b["BoardRides"])/int(b["Trains"]) -
                                            int(a["BoardRides"])/int(a["Trains"]), 2),
            "Rides 2024": a["BoardRides"], "Rides 2025": b["BoardRides"],
            "Trains 2024": a["Trains"], "Trains 2025": b["Trains"],
        })
    assert [sum(row[k] for row in rows) for k in
            ("Rides change", "Trains change", "Revenue change")] == [-30903, -142, -942723]
    return rows


def stations():
    stops = {r["station"]: r for r in read("../data/corridor_stops.csv") if r["state"] == "ME"}
    activity = read("../data/amtrak_maine_station_activity_fy2025.csv")
    assert len(stops) == len(activity) == 6 and set(stops) == {r["station"] for r in activity}
    total = sum(int(r["maine_station_ons_offs"]) for r in activity)
    assert total == 414734
    rows = []
    for r in activity:
        assert r["fiscal_year"] == "2025"
        name = r["station"]
        count = int(r["maine_station_ons_offs"])
        s = stops[name]
        rows.append({"Station": name, "Code": r["station_code"], "Latitude": s["latitude"],
                     "Longitude": s["longitude"], "Activity": count,
                     "Maine share": f"{count/total:.1%}", "Stop order": s["stop_order"]})
    return sorted(rows, key=lambda r: -r["Activity"])


if __name__ == "__main__":
    write("TrackWork.csv", work_period())
    write("MaineStations.csv", stations())
