# Refresh and review

This is a versioned snapshot with fixed comparisons. Rebuilding data does not automatically revise the written conclusions.

1. Save a new branch. Record the reporting cutoff and source URL for each agency. Compare overlapping month rows before choosing a packet vintage. Preserve prior releases in Git history.
2. Append observed route months only. Use calendar dates, include published zeros and preserve missing months as missing. Add matching board rows when available. Keep all other sources at their native frequency. Document discrepancies.
3. Update the calendar bounds and fixed comparison windows in the SQL views, query file, benchmark loops, regression controls and dashboard labels. Move projected months forward. Do not copy forecasts into historical data.
4. Run `python rebuild_database.py` and `python tableau/build_views.py`, then `python -m unittest discover -s tests -v`. Inspect any changed controls against the source, including board annual totals. Review the generated CSVs in Excel using Data → From Text/CSV. Keep MonthStart as a date, percentage columns as fractions and empty fields blank.
5. Review the dashboard filters and heatmap, the source notes, chart assets, PDF and README by hand. Refresh all three independent Tableau connections. Keep the disruption comparison fixed to 2025 vs 2024 and the station map to Amtrak FY2025 unless intentionally revising their scope. The original Excel file and original 2026 board extracts remain version-one reference files.
6. Review the Git diff, run the validation workflow and check Pages after deployment. Update LinkedIn only after the site is available. No credentials or personal files belong in this repository.
