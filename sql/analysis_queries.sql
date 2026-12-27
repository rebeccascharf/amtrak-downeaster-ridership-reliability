-- Amtrak Downeaster 2024-2026 | analyst query pack
-- Reporting conventions: calendar-year route ridership != fiscal-year Amtrak figures.
-- NNEPRA's reporting FY starts in July; FRA fiscal FY starts in October.
-- See docs/METHODOLOGY.md before comparing figures.

-- Q01 | Calendar-year totals and completeness: avoid calling 2026 a full year.
SELECT year, COUNT(*) AS reported_months, SUM(route_ridership) AS riders,
       MIN(date) AS first_month, MAX(date) AS last_month
FROM monthly_route_ridership GROUP BY year ORDER BY year;

-- Q02 | Like-for-like Jan-Oct comparison (all three years).
SELECT year, SUM(route_ridership) AS jan_oct_riders,
       ROUND(AVG(route_ridership),0) AS average_monthly_riders
FROM monthly_route_ridership
WHERE month<=10 GROUP BY year ORDER BY year;

-- Q03 | Monthly year-over-year changes, bounded to observed months.
SELECT year, month_name, route_ridership, prior_year_ridership,
       yoy_absolute, yoy_pct FROM v_monthly_yoy
WHERE year IN (2025,2026)
ORDER BY year,month;

-- Q04 | Seasonal averages from COMPLETE calendar years only.
SELECT season, ROUND(AVG(route_ridership),0) AS average_monthly_riders,
       COUNT(*) AS months_observed
FROM monthly_route_ridership WHERE year IN (2024,2025)
GROUP BY season
ORDER BY CASE season WHEN 'Winter' THEN 1 WHEN 'Spring' THEN 2
                    WHEN 'Summer' THEN 3 ELSE 4 END;

-- Q05 | Peak and lowest demand months (calendar-year 2026 YTD).
SELECT date, route_ridership FROM monthly_route_ridership
WHERE year=2026 ORDER BY route_ridership DESC;

-- Q06 | NNEPRA board actual vs budget, calculated WITHIN board source.
SELECT * FROM v_board_budget_variance ORDER BY date;

-- Q07 | NNEPRA monthly endpoint vs customer OTP: distinct measures, never average naively.
SELECT date, trains_operated, end_point_otp_pct, nnepra_customer_otp_pct,
       nnepra_customer_otp_pct-end_point_otp_pct AS customer_minus_endpoint_pp
FROM nnepra_board_monthly_operating_2026 ORDER BY date;

-- Q08 | FRA quarterly CUSTOMER OTP, a different reporting program and grain.
SELECT fy_quarter, quarter_start, customer_otp_pct
FROM fra_downeaster_quarterly_customer_otp ORDER BY quarter_order;

-- Q09 | Maine FY25 station boards+alights, not total route ridership.
SELECT station, maine_station_ons_offs,
       ROUND(100.0*maine_station_ons_offs/
         (SELECT SUM(maine_station_ons_offs)
          FROM amtrak_maine_station_activity_fy2025),1) AS pct_maine_activity
FROM amtrak_maine_station_activity_fy2025
ORDER BY maine_station_ons_offs DESC;

-- Q10 | Source reconciliation: verify before comparing budget to route history.
SELECT * FROM v_ridership_source_discrepancy ORDER BY date;

-- Q11 | Month-by-month 2026 rider and customer OTP comparison (exploratory).
-- These are distinct operational KPIs, not a causal test or an estimate
-- of train occupancy. Only ten paired observations are available.
SELECT a.date,a.route_ridership,b.nnepra_customer_otp_pct,b.trains_operated
FROM monthly_route_ridership a
JOIN nnepra_board_monthly_operating_2026 b ON a.date=b.date
ORDER BY a.date;

-- Q12 | Same-period growth rate 2026 vs 2025.
WITH y AS (
 SELECT year, SUM(route_ridership) AS riders
 FROM monthly_route_ridership WHERE month<=10 AND year IN (2025,2026)
 GROUP BY year
)
SELECT cur.riders AS jan_oct_2026, prev.riders AS jan_oct_2025,
       cur.riders-prev.riders AS incremental_riders,
       ROUND(100.0*(cur.riders-prev.riders)/prev.riders,2) AS yoy_pct
FROM y cur CROSS JOIN y prev WHERE cur.year=2026 AND prev.year=2025;
