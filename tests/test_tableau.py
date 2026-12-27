"""Reconcile the Tableau dashboards with their source rows and known totals."""
import unittest
from tableau import build_views as views


class TableauChecks(unittest.TestCase):
    def test_published_extracts(self):
        for name, rows in [('TrackWork.csv', views.work_period()),
                           ('MaineStations.csv', views.stations())]:
            with self.subTest(name=name):
                saved = views.read(name)
                self.assertEqual(saved, [{k: str(v) for k, v in row.items()} for row in rows])

    def test_work_months(self):
        raw = {(int(r["year"]), int(r["month"])): r for r in views.read("../data/operations.csv")}
        work = views.work_period()
        self.assertEqual([r['Month'] for r in work], ['04 April', '05 May', '06 June', '07 July'])
        for month, row in enumerate(work, 4):
            a, b = raw[2024, month], raw[2025, month]
            for field, source in [('Trains change','trains_operated'), ('Rides change','board_route_ridership'),
                                  ('On time change pp','nnepra_customer_otp_pct'), ('Revenue change','ticket_revenue_usd')]:
                self.assertEqual(row[field], int(b[source])-int(a[source]))
            load_a, load_b = [int(r['board_route_ridership']) / int(r['trains_operated']) for r in (a,b)]
            self.assertEqual(row['Rides per train change'], round(load_b-load_a, 2))
        self.assertEqual(min(work, key=lambda r: r['Rides change'])['Month'], '05 May')
        self.assertEqual(min(work, key=lambda r: r['Trains change'])['Month'], '06 June')

    def test_station_key_and_coverage(self):
        rows = views.stations()
        self.assertEqual([r['Code'] for r in rows], ['POR','BRK','WEM','SAO','FRE','ORB'])
        self.assertEqual({int(r['Stop order']) for r in rows}, set(range(7,13)))
        self.assertEqual(len({(r['Longitude'],r['Latitude']) for r in rows}), 6)
        self.assertTrue(all(43 < float(r['Latitude']) < 44 and -71 < float(r['Longitude']) < -69 for r in rows))
        total = sum(r['Activity'] for r in rows)
        self.assertEqual(total, 414734)
        self.assertEqual(round(100*sum(r['Activity'] for r in rows[:2])/total,1), 60.3)
