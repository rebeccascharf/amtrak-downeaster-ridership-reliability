-- Downeaster portfolio | SQLite 3 | independent source grains
PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS monthly_route_ridership (
  year INTEGER NOT NULL CHECK(year BETWEEN 2024 AND 2026),
  month INTEGER NOT NULL CHECK(month BETWEEN 1 AND 12),
  month_name TEXT NOT NULL,
  date TEXT PRIMARY KEY,
  calendar_quarter TEXT NOT NULL,
  season TEXT NOT NULL,
  route_ridership INTEGER NOT NULL CHECK(route_ridership>=0),
  source_url TEXT NOT NULL,
  UNIQUE (year, month)
);

CREATE TABLE IF NOT EXISTS nnepra_board_monthly_operating_2026 (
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
FROM nnepra_board_monthly_operating_2026;

CREATE VIEW IF NOT EXISTS v_ridership_source_discrepancy AS
SELECT a.date, a.route_ridership AS monthly_history,
       b.board_route_ridership AS board_packet,
       a.route_ridership-b.board_route_ridership AS delta
FROM monthly_route_ridership a
JOIN nnepra_board_monthly_operating_2026 b ON a.date=b.date
WHERE a.route_ridership<>b.board_route_ridership;

CREATE INDEX IF NOT EXISTS idx_ride_year_month ON monthly_route_ridership(year,month);
