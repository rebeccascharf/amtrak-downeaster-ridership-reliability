# Data dictionary and grain control

| File | Grain | Selected columns | Important guardrail |
|---|---|---|---|
| `monthly_route_ridership.csv` | One calendar month × year | `date`, `year`, `month`, `route_ridership` | Primary trend source; 2026 ends October |
| `nnepra_board_monthly_operating_2026.csv` | One NNEPRA board reporting month | `board_route_ridership`, `board_ridership_budget`, `trains_operated`, `passenger_miles`, `end_point_otp_pct`, `nnepra_customer_otp_pct` | Source-specific operating values; July–June FY |
| `fra_downeaster_quarterly_customer_otp.csv` | One FRA federal fiscal quarter | `fy_quarter`, `customer_otp_pct` | Federal FY Oct–Sep; customer OTP distinct from monthly NNEPRA |
| `amtrak_maine_station_activity_fy2025.csv` | Maine station in FY2025 | `station_code`, `maine_station_ons_offs` | Ons+offs, not route rider totals |
| `amtrak_fy2025_route_reference.csv` | Full Downeaster route, Amtrak FY2025 | `full_route_fy_riders`, `downeaster_full_route_customer_otp_pct` | Fiscal benchmark, distinct from 2025 calendar history |
| `source_reconciliation_2026.csv` | Source disagreement month | `monthly_history_ridership`, `november_board_ridership`, `difference_monthly_minus_board` | Records conflicting official published numbers explicitly |

All underlying CSV observations include a `source_url` field. Units: ridership/ons+offs are counts, ticket revenue in USD, OTP in **percentage points from 0 to 100** in CSV/SQLite, and visualized as percentages. Excel's OTP cells are stored as fractions to use Excel percentage number formatting.
