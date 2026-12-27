# Data dictionary

| File | One row represents | Definition |
|---|---|---|
| data/monthly_route_ridership.csv | Month, Jan 2013–Oct 2026 | Calendar date is the first day. Route rides are counts. Winter is Dec–Feb, spring Mar–May, summer Jun–Aug and fall Sep–Nov. |
| data/operations.csv | Calendar month, Jan 2024–Oct 2026 | NNEPRA fiscal year ends in June. Actual and budget are route rides. Revenue is nominal USD. Train count is operated service. Passenger miles measure aggregate distance traveled. OTP rates are percentages (0–100). |
| data/nnepra_board_monthly_operating_2026.csv | Original 2026 board extract | Retained for the original workbook. Already included in operations.csv. Never append twice. |
| data/service_events.csv | Dated event or report | The equipment event uses the board discussion date. |
| data/corridor_stops.csv | Station | South-to-north order, state and approximate decimal degrees. Latitude north, longitude west negative. |
| data/amtrak_maine_station_activity_fy2025.csv | Maine station in Amtrak FY25 | Boardings plus alightings. Only Maine stops have these counts. |
| data/amtrak_fy2025_route_reference.csv | Amtrak fiscal year | Fiscal route passengers, route customer OTP percent and Maine station events. |
| data/fra_downeaster_quarterly_customer_otp.csv | Federal fiscal quarter | Route customer OTP in percent, quarter order and start date. |
| analysis/source_differences.csv | Conflicting month | Route history minus board figures. The original reconciliation is preserved under data/. |
| analysis/service_comparison.csv | April–July window | Rides and dollars per train are ratios of totals. |
| analysis/monthly_service.csv | Board month | Monthly operating rates. The OTP gap is customer minus endpoint, in percentage points. |
| analysis/backtest.csv | Historical target month | Observed counts, two benchmark predictions and absolute errors in rides. |
| analysis/outlook.csv | Unobserved scenario month | Estimates only, never used as actuals. |
| tableau/Downeaster.csv | Calendar month | All 166 route rows. Blank operations before 2024. OTP and annual changes are fractions for percentage formatting. YearToDate and RollingYear are cumulative values. RollingQuarterMean is a trailing three-month mean. |

Keep monthly route, fiscal, station and quarterly tables separate. Use the date for monthly comparisons. Aggregate rides per train as SUM(BoardRides) / SUM(Trains). Avoid summing ratios or precomputed cumulative values. No prior-year change is defined when prior rides are zero or absent.
