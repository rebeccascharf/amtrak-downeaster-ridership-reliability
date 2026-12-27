"""Regression tests for the October 2026 release. Update controls on refresh."""
import csv
import io
import re
import sqlite3
import tempfile
import unittest
import zipfile
import xml.etree.ElementTree as ET
from pathlib import Path

import rebuild_database as build

ROOT=build.ROOT

class RailAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db=build.database(':memory:')
        cls.temp=tempfile.TemporaryDirectory()
        cls.out=Path(cls.temp.name)
        cls.payload=build.export(cls.db,cls.out)

    @classmethod
    def tearDownClass(cls):
        cls.db.close()
        cls.temp.cleanup()

    def q(self,sql):
        return self.db.execute(sql).fetchall()

    def test_calendar(self):
        dates=[a[0] for a in self.q('SELECT date FROM monthly_route_ridership ORDER BY date')]
        self.assertEqual(dates,[f'{2013+i//12}-{1+i%12:02}-01' for i in range(166)])
        self.assertEqual(self.q('SELECT date FROM monthly_route_ridership WHERE route_ridership=0'),[('2020-05-01',)])
        self.assertEqual(self.q('SELECT date FROM operations ORDER BY date'),[(x,) for x in dates[-34:]])
        self.assertEqual(self.q('SELECT count(*) FROM v_export WHERE Trains IS NULL'),[(132,)])

    def test_published_totals(self):
        self.assertEqual(self.q('SELECT year,sum(route_ridership) FROM monthly_route_ridership WHERE year>=2024 AND month<=10 GROUP BY year ORDER BY year'),[(2024,494281),(2025,453308),(2026,499237)])
        self.assertEqual(self.q('SELECT sum(maine_station_ons_offs),count(*) FROM amtrak_maine_station_activity_fy2025'),[(414734,6)])
        self.assertEqual(self.q('SELECT count(*),count(maine_station_ons_offs) FROM corridor_stops LEFT JOIN amtrak_maine_station_activity_fy2025 USING(station)'),[(12,6)])
        self.assertEqual(self.q('SELECT count(*),max(quarter_start) FROM fra_downeaster_quarterly_customer_otp'),[(5,'2026-04-01')])

    def test_source_exceptions(self):
        self.assertEqual(self.q('SELECT date,delta FROM v_ridership_source_discrepancy ORDER BY date'),[('2026-05-01',6),('2026-06-01',74)])
        self.assertEqual(self.q('SELECT fiscal_year,sum(trains_operated),sum(board_route_ridership),sum(passenger_miles) FROM operations WHERE fiscal_year IN (2025,2026) GROUP BY fiscal_year ORDER BY 1'),[(2025,3457,552649,48270709),(2026,3576,568310,49128266)])
        self.assertEqual(self.q('SELECT sum(passenger_miles)-44717975 FROM operations WHERE fiscal_year=2026'),[(4410291,)])

    def test_work(self):
        self.assertEqual(self.q('SELECT year,board_rides,trains FROM v_work_window ORDER BY year'),[(2024,204095,1210),(2025,173192,1068),(2026,208265,1211)])
        self.assertEqual(self.q('SELECT sum(gain) FROM v_comparison WHERE month BETWEEN 4 AND 7'),[(35153,)])
        self.assertEqual(self.q('SELECT gap_2024 FROM v_comparison WHERE month>=9 ORDER BY month'),[(-1504,),(4956,)])

    def test_ops(self):
        self.assertFalse(self.q('SELECT * FROM operations WHERE trains_operated<=0 OR ticket_revenue_usd<0 OR board_ridership_budget<=0 OR fiscal_year<>year+(month>6)'))
        self.assertEqual(self.q('SELECT end_point_otp_pct,nnepra_customer_otp_pct FROM operations WHERE date="2026-10-01"'),[(63,76)])

    def test_queries(self):
        sql=(ROOT/'sql/analysis_queries.sql').read_text(encoding='utf8')
        queries=[x for x in re.sub(r'--[^\n]*','',sql).split(';') if x.strip()]
        self.assertEqual(len(queries),20)
        for q in queries:
            self.assertTrue(self.q(q))

    def test_exports_and_forecast(self):
        for f in self.out.rglob('*.csv'):
            self.assertEqual(f.read_bytes(),(ROOT/f.relative_to(self.out)).read_bytes(),str(f))
        with (self.out/'analysis/backtest.csv').open() as f:
            scored=list(csv.reader(f))[1:]
        self.assertEqual(len(scored),46)
        self.assertEqual(scored[-1][:4],['2026-10-01','58519','49539','50799.0'])
        self.assertEqual(self.q('SELECT max(date) FROM monthly_route_ridership'),[('2026-10-01',)])

    def test_published_database_and_html(self):
        with sqlite3.connect((ROOT/'downeaster_analytics.sqlite').as_uri()+'?mode=ro',uri=True) as db:
            self.assertEqual(db.execute('PRAGMA integrity_check').fetchone(),('ok',))
            for table in build.TABLES:
                q='SELECT * FROM '+table+' ORDER BY 1,2'
                self.assertEqual(db.execute(q).fetchall(),self.q(q))
        html=(ROOT/'dashboard/Downeaster_Interactive_Dashboard.html').read_text(encoding='utf8')
        self.assertIn(self.payload,html)
        self.assertEqual(html,build.refresh_html(html,self.payload))

    def test_documents(self):
        with zipfile.ZipFile(ROOT/'Downeaster_Ridership_Executive_Analysis.xlsx') as z:
            self.assertIsNone(z.testzip())
        self.assertTrue((ROOT/'docs/Downeaster_Executive_Case_Study.pdf').read_bytes().startswith(b'%PDF'))
        for link in re.findall(r'\]\(([^)]+)\)',(ROOT/'README.md').read_text(encoding='utf8')):
            if not link.startswith(('https://','#')):
                self.assertTrue((ROOT/link).exists(),link)
