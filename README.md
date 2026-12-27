# Amtrak Downeaster — Seasonal Ridership & Service Reliability (2024–2026)

**Independent railway analytics portfolio case study | Excel · SQLite · SQL · Interactive visualization · Tableau-ready datasets**

[**Open the interactive dashboard**](https://rebeccascharf.github.io/amtrak-downeaster-ridership-reliability/) · [Read the case study](docs/Downeaster_Executive_Case_Study.pdf) · [Explore the SQL](sql/analysis_queries.sql)

Downeaster ridership grew **10.1%** from January–October 2025 to the same months in 2026. Compared with 2024, the gain was **1.0%**. How should planners interpret that recovery when assessing summer capacity and service reliability?

![Downeaster analysis overview](assets/analysis_preview.png)

## Explore the work

| Artifact | What it contains |
|---|---|
| [Interactive dashboard](dashboard/Downeaster_Interactive_Dashboard.html) | Download the HTML file and open it in a browser to explore six interactive charts offline. |
| [Executive case study (PDF)](docs/Downeaster_Executive_Case_Study.pdf) | Two-page, executive-ready narrative with decisions and limitations |
| [Excel analysis](Downeaster_Ridership_Executive_Analysis.xlsx) | Raw source tables, formula-based year comparisons, summary KPIs, charts, quality assurance |
| [SQLite database](downeaster_analytics.sqlite) | Five source-specific tables and three analysis views |
| [SQL query pack](sql/analysis_queries.sql) | 12 reproducible questions covering seasonality, year-over-year comparisons, reliability, budgets, and source discrepancies |
| [Source reconciliation](data/source_reconciliation_2026.csv) | Documents discrepancies between two NNEPRA reports |

## Executive summary

The **34 monthly observations** cover January 2024 through October 2026.

| KPI | Result | Reporting basis |
|---|---:|---|
| 2024 route riders | 588,136 | Full calendar year, NNEPRA monthly history |
| 2025 route riders | 542,750 | Full calendar year, NNEPRA monthly history |
| Jan–Oct 2024 | 494,281 | Ten matching calendar months |
| Jan–Oct 2025 | 453,308 | Ten matching calendar months |
| Jan–Oct 2026 | 499,237 | Ten observed months, **not annualized** |
| Jan–Oct 2026 vs Jan–Oct 2025 | **+10.1%** (+45,929 rides) | Matched-month comparison |
| Highest observed 2026 month | **July: 63,374** | Route ridership |
| NNEPRA October 2026 customer / endpoint OTP | **76% / 63%** | Two distinct monthly measures |
| FRA Downeaster FY2026 Q3 customer OTP | **92%** | Federal fiscal quarter, April–June 2026 |
| Amtrak FY2025 Maine station activity | **414,734** | Sum of in-state station boardings **and** alightings |

## Questions answered

1. How does ridership change from month to month and across calendar years?
2. Where are the seasonal peaks, valleys and year-over-year changes?
3. Are NNEPRA monthly operating results above or below the **board's** own ridership budgets?
4. What do endpoint versus customer on-time measures reveal, without treating them as interchangeable?
5. How does FRA quarterly customer OTP evolve, and how is it distinct from NNEPRA's monthly measures?
6. What share of Maine FY2025 station activity occurred at each stop?
7. Do supposedly matching NNEPRA ridership reports agree?

## Findings and decision implications

**1. Ridership recovered to just above 2024 levels.** From January through October 2026, the Downeaster recorded **499,237 rides**, up **10.1%** from 2025 and **1.0%** from 2024. The smaller two-year gain matters when estimating future demand. Each year covers the same ten months in this comparison.

**2. Summer warrants a closer look at capacity.** Across 2024 and 2025, summer averaged 53,811 rides per month, about 28% above the winter average of 42,094. July 2026 reached **63,374** rides, compared with **34,195** in February. *Recommended investigation:* examine train-level load factors, actual seat supply and schedule patterns before asserting peak crowding or prescribing more frequency.

**3. Customer-experience and train endpoint OTP tell different stories.** In October 2026 NNEPRA reports 76% customer OTP and 63% endpoint OTP. Neither metric alone identifies the cause of delays. FRA's FY2026 Q3 route customer OTP was 92%, but that is a separate **quarterly federal report**.

**4. Two official NNEPRA reports disagree slightly.** The monthly history reports **46,036** for May and **50,312** for June 2026; the November board packet reports **46,030** and **50,238**. Differences: **+6** and **+74** rides (history minus board). I use the history consistently for the seasonality analysis and board values consistently for the board-budget analysis.

**5. Maine station counts are not route ridership.** Amtrak's FY2025 Maine station boardings+alightings total **414,734**; Portland accounts for **40.3%** of this specific in-state station activity, not 40.3% of full-route ridership.

## Methods, source granularity and interpretation

- **NNEPRA monthly history:** one row per calendar month per year; **full-route ridership**. Comparisons of partial years use the exact same months.
- **NNEPRA November 2026 board packet:** separate source, monthly board actual/budget ridership, trains operated, passenger miles, endpoint OTP and customer OTP. The packet's **NNEPRA fiscal year turns over in July**.
- **FRA:** federal fiscal-year quarters (October–September), customer OTP based on passengers' arrival punctuality (within 15 minutes). **Do not combine** this directly with NNEPRA monthly OTP or interpret its movements as causal results of ridership.
- **Amtrak FY2025 Maine:** the six Maine station **ons+offs**, not a complete route-wide passenger count. The same factsheet reports **549,121** FY2025 full-route rides and **78.4%** FY2025 full-route customer OTP, which are not substituted for the calendar monthly history.
- **No causal inference:** observational aggregates cannot establish that ridership volume drives punctuality, nor reveal capacity utilization, passenger load factor, cancellations, or exact boarding origins/destinations.

Expanded definitions, validation checks and primary-source links are in [the methodology](docs/METHODOLOGY.md).

## Reproduce locally

```bash
python rebuild_database.py
```

Run the script in a fresh copy of the repository. It uses the Python 3 standard library and replaces `downeaster_analytics.sqlite`. Open that file in SQLiteStudio, then execute [analysis_queries.sql](sql/analysis_queries.sql). Alternatively, inspect the prepared query outputs in [`analysis/`](analysis/).

The Excel workbook uses source-specific sheets and formulas for comparable-period calculations. The HTML dashboard includes offline Plotly JavaScript (no online account needed).

## Project structure

```text
Downeaster_Ridership_Executive_Analysis.xlsx
downeaster_analytics.sqlite
rebuild_database.py
README.md
data/                 Five original-source CSVs + source reconciliation CSV
sql/                  SQLite schema and 12 analysis queries
analysis/             Reproducible CSV query results
dashboard/            Standalone offline interactive HTML
assets/               Portfolio visualization preview
docs/                 Executive case study PDF, data dictionary and methodology
```

## Sources

1. [NNEPRA Monthly Ridership History](https://www.nnepra.com/wp-content/uploads/2026/12/MASTER-Ridership-Chart-NNEPRA.com_.pdf), reporting through October 2026.
2. [NNEPRA Board Briefing Packet — Nov 23, 2026](https://www.nnepra.com/wp-content/uploads/2026/12/2026-1123-Board-Packet-FINAL.pdf), operating figures and performance metrics.
3. [Amtrak FY2025 Maine Factsheet](https://www.amtrak.com/content/dam/projects/dotcom/english/public/documents/corporate/statefactsheets/MAINE25.pdf), in-state stations and FY customer OTP.
4. [FRA FY2026 Q3 Performance and Service Quality Report](https://railroads.fra.dot.gov/sites/fra.dot.gov/files/2026-10/FY26%20Q3%20Performance%20and%20Service%20Quality%20Report_PDFa.pdf), full-route customer OTP.

*Independent educational portfolio project. Not affiliated with, endorsed by, or sponsored by Amtrak, NNEPRA, or FRA. Data preparation, analysis, writing and visualization used AI assistance.*
