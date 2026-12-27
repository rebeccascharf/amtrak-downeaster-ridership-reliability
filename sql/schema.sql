-- Downeaster portfolio | SQLite 3 | independent source grains
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS monthly_route_ridership (
  year INTEGER NOT NULL CHECK(year BETWEEN 2013 AND 2100),
  month INTEGER NOT NULL CHECK(month BETWEEN 1 AND 12),
  month_name TEXT NOT NULL,
  date TEXT PRIMARY KEY,
  calendar_quarter TEXT NOT NULL,
  season TEXT NOT NULL,
  route_ridership INTEGER NOT NULL CHECK(route_ridership>=0),
  source_url TEXT NOT NULL,
  UNIQUE (year, month)
);

CREATE TABLE IF NOT EXISTS operations (
  year INTEGER NOT NULL,
  month INTEGER NOT NULL,
  date TEXT PRIMARY KEY,
  fiscal_year INTEGER NOT NULL,
  board_route_ridership INTEGER NOT NULL,
  board_ridership_budget INTEGER NOT NULL,
  trains_operated INTEGER,
  passenger_miles INTEGER,
  end_point_otp_pct REAL CHECK(end_point_otp_pct BETWEEN 0 AND 100),
  nnepra_customer_otp_pct REAL CHECK(nnepra_customer_otp_pct BETWEEN 0 AND 100),
  ticket_revenue_usd INTEGER,
  source_url TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS amtrak_maine_station_activity_fy2025 (
  station TEXT NOT NULL,
  station_code TEXT PRIMARY KEY,
  fiscal_year INTEGER NOT NULL,
  maine_station_ons_offs INTEGER NOT NULL,
  source_url TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS fra_downeaster_quarterly_customer_otp (
  fy_quarter TEXT PRIMARY KEY,
  quarter_order INTEGER NOT NULL UNIQUE,
  quarter_start TEXT NOT NULL,
  customer_otp_pct REAL NOT NULL CHECK(customer_otp_pct BETWEEN 0 AND 100),
  source_url TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS amtrak_fy2025_route_reference (
  fiscal_year INTEGER PRIMARY KEY,
  downeaster_full_route_customer_otp_pct REAL,
  full_route_fy_riders INTEGER,
  maine_ons_offs INTEGER,
  source_url TEXT NOT NULL
);

CREATE VIEW IF NOT EXISTS v_monthly_yoy AS
SELECT a.year, a.month, a.month_name, a.date, a.route_ridership,
       p.route_ridership AS prior_year_ridership,
       a.route_ridership - p.route_ridership AS yoy_absolute,
       ROUND(100.0 * (a.route_ridership - p.route_ridership)
            / NULLIF(p.route_ridership,0), 2) AS yoy_pct
FROM monthly_route_ridership a
LEFT JOIN monthly_route_ridership p
  ON p.year=a.year-1 AND p.month=a.month;

CREATE VIEW IF NOT EXISTS v_board_budget_variance AS
SELECT date, fiscal_year, board_route_ridership AS actual,
       board_ridership_budget AS budget,
       board_route_ridership-board_ridership_budget AS variance_riders,
       ROUND(100.0*(board_route_ridership-board_ridership_budget) /
             NULLIF(board_ridership_budget,0),1) AS variance_pct
FROM operations;

CREATE VIEW IF NOT EXISTS v_ridership_source_discrepancy AS
SELECT a.date, a.route_ridership AS monthly_history,
       b.board_route_ridership AS board_packet,
       a.route_ridership-b.board_route_ridership AS delta
FROM monthly_route_ridership a
JOIN operations b ON a.date=b.date
WHERE a.route_ridership<>b.board_route_ridership;

CREATE INDEX IF NOT EXISTS idx_ride_year_month ON monthly_route_ridership(year,month);

-- Keep the original 2026 interface for older queries.
CREATE VIEW nnepra_board_monthly_operating_2026 AS
SELECT * FROM operations WHERE year=2026;
CREATE TABLE corridor_stops(
  stop_order INTEGER PRIMARY KEY, station TEXT UNIQUE, state TEXT,
  latitude REAL, longitude REAL, coordinate_source TEXT
);
CREATE TABLE service_events(
  date TEXT PRIMARY KEY, event TEXT, scope TEXT, source_url TEXT
);
CREATE VIEW v_service AS
SELECT *, ROUND(board_route_ridership*1.0/NULLIF(trains_operated,0),2) AS rides_per_train,
       ROUND(ticket_revenue_usd*1.0/NULLIF(trains_operated,0),2) AS revenue_per_train,
       nnepra_customer_otp_pct-end_point_otp_pct AS otp_gap_pp
FROM operations;

-- No padding of 2026 or substitution of station counts.
CREATE VIEW v_trends AS
SELECT year, month, date, route_ridership,
       SUM(route_ridership) OVER (PARTITION BY year ORDER BY month) AS ytd,
       RANK() OVER (PARTITION BY year ORDER BY route_ridership DESC) AS peak_rank,
       CASE WHEN COUNT(*) OVER w=3 THEN ROUND(AVG(route_ridership) OVER w,1) END AS mean_3m,
       CASE WHEN COUNT(*) OVER t=12 THEN SUM(route_ridership) OVER t END AS rides_12m
FROM monthly_route_ridership
WINDOW w AS (ORDER BY date ROWS BETWEEN 2 PRECEDING AND CURRENT ROW),
       t AS (ORDER BY date ROWS BETWEEN 11 PRECEDING AND CURRENT ROW);

CREATE VIEW v_work_window AS
SELECT year, SUM(board_route_ridership) AS board_rides,
       SUM(trains_operated) AS trains,
       ROUND(1.0*SUM(board_route_ridership)/SUM(trains_operated),2) AS rides_per_train,
       SUM(ticket_revenue_usd) AS revenue_usd,
       ROUND(1.0*SUM(ticket_revenue_usd)/SUM(trains_operated),2) AS usd_per_train
FROM operations WHERE month BETWEEN 4 AND 7
GROUP BY year HAVING COUNT(*)=4;

CREATE VIEW v_comparison AS
SELECT a.month, a.date, a.route_ridership, a.ytd,
       a.ytd-b.ytd AS gap_2024, a.ytd-c.ytd AS gap_2025,
       a.route_ridership-c.route_ridership AS gain
FROM v_trends a JOIN v_trends b ON b.month=a.month AND b.year=2024
JOIN v_trends c ON c.month=a.month AND c.year=2025 WHERE a.year=2026;

-- One row per observed month. A zero in history remains a real zero.
CREATE VIEW v_export AS
SELECT h.date AS MonthStart,h.year AS Year,h.month AS MonthNumber,h.month_name AS MonthName,
       h.route_ridership AS RouteRides,h.yoy_pct/100.0 AS AnnualChange,
       t.ytd AS YearToDate,t.rides_12m AS RollingYear,t.mean_3m AS RollingQuarterMean,
       s.board_route_ridership AS BoardRides,s.board_ridership_budget AS Budget,
       s.trains_operated AS Trains,s.ticket_revenue_usd AS TicketUSD,
       s.rides_per_train AS RidesPerTrain,s.revenue_per_train AS DollarsPerTrain,
       s.end_point_otp_pct/100.0 AS EndpointOTP,s.nnepra_customer_otp_pct/100.0 AS CustomerOTP,
       CASE WHEN h.year=2025 AND h.month BETWEEN 4 AND 7 THEN 'Work months'
            WHEN h.month BETWEEN 4 AND 7 THEN 'Same months, other years' ELSE 'Other months' END AS Period
FROM v_monthly_yoy h JOIN v_trends t USING(date) LEFT JOIN v_service s USING(date);
