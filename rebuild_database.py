"""Rebuild the published snapshot with Python 3.10+ and SQLite. No network."""
import csv
import json
import os
import sqlite3
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TABLES = ['monthly_route_ridership','operations','corridor_stops','service_events',
          'amtrak_maine_station_activity_fy2025','fra_downeaster_quarterly_customer_otp',
          'amtrak_fy2025_route_reference']
EXPORTS = {
    'analysis/ytd_by_year': 'SELECT year,SUM(route_ridership) riders FROM monthly_route_ridership WHERE month<=10 GROUP BY year ORDER BY year',
    'analysis/monthly_yoy_2026':'SELECT * FROM v_monthly_yoy WHERE year=2026 ORDER BY month',
    'analysis/board_budget_variance':'SELECT * FROM v_board_budget_variance ORDER BY date',
    'analysis/station_activity':'SELECT * FROM amtrak_maine_station_activity_fy2025 ORDER BY maine_station_ons_offs DESC',
    'analysis/fra_quarterly_otp':'SELECT fy_quarter,quarter_start,customer_otp_pct FROM fra_downeaster_quarterly_customer_otp ORDER BY quarter_order',
    'analysis/service_comparison':'SELECT * FROM v_work_window ORDER BY year',
    'analysis/monthly_service':'SELECT * FROM v_service ORDER BY date',
    'analysis/cumulative_comparison':'SELECT * FROM v_comparison ORDER BY month',
    'analysis/source_differences':'SELECT * FROM v_ridership_source_discrepancy ORDER BY date',
    'tableau/Downeaster':'SELECT * FROM v_export ORDER BY MonthStart'
}

def database(path):
    db = sqlite3.connect(path)
    db.executescript((ROOT/'sql/schema.sql').read_text(encoding='utf8'))
    for table in TABLES:
        with (ROOT/f'data/{table}.csv').open(encoding='utf8',newline='') as f:
            reader=csv.reader(f)
            fields=next(reader)
            if fields != [x[1] for x in db.execute(f'PRAGMA table_info({table})')]:
                raise ValueError(f'Column mismatch in {table}')
            db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' for _ in fields)})",reader)
    db.commit()
    return db

def save(path,columns,rows):
    path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('w',encoding='utf8',newline='') as f:
        w=csv.writer(f)
        w.writerow(columns)
        # SQLite versions differ on signed zero after ROUND. Canonicalize CSV zeros.
        for row in rows:
            w.writerow(0.0 if isinstance(v,float) and v==0 else v for v in row)

def forecast(history,folder):
    """Backtest growing histories at a lead of one or two months.
    Both seasonal forecasts are identical at either lead, so score each target once.
    """
    rows=[]
    for (yr,month),actual in sorted(history.items()):
        if yr<2023:
            continue
        last=history[yr-1,month]
        mean=(last+history[yr-2,month])/2
        rows.append([f'{yr}-{month:02}-01',actual,last,mean,abs(actual-last),abs(actual-mean)])
    save(folder/'backtest.csv',['date','actual','last_year','two_year_mean','abs_error_last','abs_error_mean'],rows)
    scores=[]
    for begin in [2023,2024,2025]:
        sample=[r for r in rows if int(r[0][:4])>=begin]
        for model,col in [('last_year',4),('two_year_mean',5)]:
            err=sum(x[col] for x in sample)
            scores.append([begin,model,len(sample),round(err/len(sample),2),round(100*err/sum(x[1] for x in sample),3)])
    save(folder/'model_scores.csv',['start_year','model','months','mae_rides','wape_pct'],scores)
    out=[]
    for m in [11,12]:
        last=history[2025,m]
        out.append([f'2026-{m}-01',last,(last+history[2024,m])/2,'illustrative estimate'])
    save(folder/'outlook.csv',['month','last_year','two_year_mean','status'],out)
    return scores,out

def export(db,out):
    for name,query in EXPORTS.items():
        rows=db.execute(query)
        save(out/(name+'.csv'),[d[0] for d in rows.description],rows)
    h=list(db.execute('SELECT year,month,route_ridership FROM monthly_route_ridership ORDER BY date'))
    scores,projection=forecast({(y,m):n for y,m,n in h},out/'analysis')
    data={'history':h,'scores':scores,'projection':projection}
    for key,query in {
        'ops':'SELECT year,month,board_route_ridership,board_ridership_budget,trains_operated,ticket_revenue_usd,end_point_otp_pct,nnepra_customer_otp_pct FROM operations ORDER BY date',
        'geo':'SELECT station,state,latitude,longitude,maine_station_ons_offs FROM corridor_stops LEFT JOIN amtrak_maine_station_activity_fy2025 USING(station) ORDER BY stop_order',
        'fra':'SELECT fy_quarter,customer_otp_pct FROM fra_downeaster_quarterly_customer_otp ORDER BY quarter_order',
        'window':'SELECT * FROM v_work_window ORDER BY year',
        'gap':'SELECT month,gap_2024,gap_2025 FROM v_comparison ORDER BY month'
    }.items():
        data[key]=list(db.execute(query))
    return json.dumps(data,separators=(',',':'))

def refresh_html(html,payload):
    start='<!--DATA--><script type="application/json" id="source">'
    end='</script><!--ENDDATA-->'
    return html.split(start)[0]+start+payload+end+html.split(end)[1]

if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=ROOT) as temp:
        folder=Path(temp)
        file=folder/'downeaster_analytics.sqlite'
        db=database(file)
        payload=export(db,folder)
        db.close()
        html=ROOT/'dashboard/Downeaster_Interactive_Dashboard.html'
        if '<!--DATA-->' in html.read_text(encoding='utf8'):
            (folder/'dashboard').mkdir()
            (folder/'dashboard'/html.name).write_text(refresh_html(html.read_text(encoding='utf8'),payload),encoding='utf8')
        for src in folder.rglob('*'):
            if src.is_file():
                os.replace(src, ROOT/src.relative_to(folder))
    print('Updated SQLite, analysis extracts, Tableau source and embedded data. Run the tests before release.')
