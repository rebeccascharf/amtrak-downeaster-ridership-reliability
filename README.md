# Amtrak Downeaster | Seasonal ridership and service reliability

[![Boston North to Brunswick. Jan–Oct 2026 rides rose 10.1% vs 2025 and 1.0% vs 2024. Open the dashboard.](assets/downeaster.png)](https://rebeccascharf.github.io/amtrak-downeaster-ridership-reliability/)

[**Explore the dashboard**](https://rebeccascharf.github.io/amtrak-downeaster-ridership-reliability/) · [**Tableau · four tabs**](https://public.tableau.com/app/profile/rebecca.scharf/viz/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Operationsoverview) · [Two-page brief](docs/Downeaster_Executive_Case_Study.pdf) · [20 SQL queries](sql/analysis_queries.sql) · [Methods and sources](docs/METHODOLOGY.md) · [Validation run](https://github.com/rebeccascharf/amtrak-downeaster-ridership-reliability/actions)

**Should planners treat the 2026 rebound as evidence that the route needs more capacity?** Check the busiest departures first. In April–July 2026, the Downeaster operated one more train than in the same period of 2024. The sharp comparison with 2025 coincides with a work program and an equipment constraint.

**Try it in Tableau.** Hover over June 2025 in [Trains operated](https://public.tableau.com/app/profile/rebecca.scharf/viz/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Operationsoverview). The route ran 58 fewer trains than in June 2024, yet carried more riders per train. Open the [historical heatmap](https://public.tableau.com/app/profile/rebecca.scharf/viz/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Downeasterseasonality) to compare the summer peak across 14 calendar years.

| [2025 disruptions](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/2025disruptions) | [Maine stations](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Mainestations) |
|:---|:---|
| [![2025 against 2024 in four matched months](tableau/service_disruptions.jpg)](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/2025disruptions) | [![Six Maine stations on a linked map and ranked chart](tableau/maine_stations.jpg)](https://public.tableau.com/views/AmtrakDowneasterMonthlyRidershipandSeasonality20132026/Mainestations) |
| May had the steepest drop in rides (−11,236). June saw the largest decrease in trains (−58). | Portland and Brunswick handled 60.3% of Maine’s FY2025 boardings and alightings. Hover over a bar to find the stop on the map. |

## The baseline changes the answer

NNEPRA recorded **499,237 rides** in January–October 2026. That was 45,929 above 2025 but only 4,956 above 2024. Through September the route still trailed 2024 by 1,504. October alone reversed that gap.

[![Cumulative difference in rides since January against each comparison year](assets/cumulative.png)](analysis/cumulative_comparison.csv)

## What happened during track work?

Tie replacement began April 1, 2025 and concluded July 29. Some midday services changed, with bus substitutions at selected stops. NNEPRA also reported a loss of more than 70 seats per trainset in April. Neither daily exposure nor the duration of the seating constraint is available here.

- **Route history.** April–July contributed 35,153 of the 45,929 additional rides in 2026, or **76.5%**. Growth across January–March and August–October was **3.8%**. Using only April–June gives 58.5% of the net gain.
- **Board operations.** The train count increased **13.4%** and rides per train rose **6.1%** during April–July versus 2025. This is an arithmetic breakdown. It cannot establish how many passengers would have traveled without construction.
- **Source check.** Board ridership is 80 rides lower than the 2026 historical series across May and June. Every service ratio below uses board figures for both inputs.

[![Rides, operated trains and rides per train across the four work months in three years](assets/service.png)](analysis/service_comparison.csv)

## Where was station use concentrated?

Portland recorded **167,342** boardings and alightings and Brunswick recorded **82,813**. Together they accounted for **250,155 of 414,734** Maine station events in Amtrak FY2025. A journey between two Maine stations contributes two events. A state total cannot serve as a route ridership figure.

## Priorities for planning

| Priority | Evidence | Next decision and data needed |
|---|---|---|
| 1 · Reliability | September to October 2026 customer punctuality fell from 92% to 76%. Endpoint punctuality fell from 85% to 63%. | Operations should inspect delay causes and affected destinations by train before changing running times. |
| 2 · Summer capacity | July 2026 recorded 63,374 rides and averaged 207 rides per train. | Check occupied seats by segment, sellouts, direction and equipment before adding frequency. |
| 3 · Work schedules | Train service and seating both changed in 2025. | Track modified departures, bus substitutions and usable seats alongside trip demand. Compare like weekdays and event calendars. |
| 4 · Station staffing | Portland and Brunswick accounted for three in five Maine station events. | Compare hourly arrivals, bus connections and queue times before adjusting shifts. Check service days before comparing smaller stops. |

## Forecast check

The prior-two-year monthly mean missed by **4,476 rides on average** across 34 historical targets, versus 4,668 for the prior-year baseline. Starting the test in 2023 reverses the ranking. The [November and December scenarios](analysis/outlook.csv) are estimates from the October cutoff, excluded from actuals. [Compare error windows](analysis/model_scores.csv).

## Explore the evidence

| Resource | Coverage or purpose |
|---|---|
| [Source tables](data/) and [dictionary](docs/DATA_DICTIONARY.md) | 166 calendar months from January 2013 through October 2026 and 34 operating months from January 2024 |
| [SQLite database](downeaster_analytics.sqlite) and [schema](sql/schema.sql) | SQLiteStudio-ready snapshot with rolling averages, rankings, year-to-date comparisons and reconciliation views |
| [Monthly extract for Tableau and Excel](tableau/Downeaster.csv) and [Tableau preview and build guide](tableau/README.md) | Full 166-row model with nullable operating data and fractional rates |
| [Original Excel workbook](Downeaster_Ridership_Executive_Analysis.xlsx) | Preserved first-release calculations for 2024–26. Use the expanded extract above for the current analysis. |
| [Offline dashboard](dashboard/Downeaster_Interactive_Dashboard.html) | Download the HTML and open locally. Plotly runs without a server. |
| [Version notes](CHANGELOG.md) and [refresh steps](docs/REFRESH.md) | Source selection, workflow and release checks |

The [Tableau guide](tableau/) includes the live previews, [work-period differences](tableau/TrackWork.csv), [station coordinates and activity](tableau/MaineStations.csv), and a [reproducible extract builder](tableau/build_views.py).

## Data flow

```mermaid
flowchart TD
    A["NNEPRA route history"] --> B["Monthly route table"]
    C["Board packets"] --> D["Monthly service table"]
    B --> E["SQLite views and source checks"]
    D --> E
    F["Amtrak stations and FRA quarters"] --> G["Separate contextual panels"]
    E --> H["CSV exports and seasonal benchmarks"]
    E --> I["Interactive dashboard"]
    G --> I
    H --> J["Tableau and Excel input"]
```

## Reproduce

Use Python 3.10+ with SQLite window functions. No packages, API keys or network calls are required. Run from the repository root in a fresh copy. The rebuild replaces generated files. Run tests first to check the published snapshot.

```sh
python -m unittest discover -s tests -v
python rebuild_database.py
python -m unittest discover -s tests -v
```

In SQLiteStudio, open the database and run [Q13–Q20](sql/analysis_queries.sql) individually to inspect the comparison windows, controls and seasonal benchmarks. See [methodology](docs/METHODOLOGY.md) for the original reports and [update procedure](docs/REFRESH.md) for the manual editorial checks.

**Rebecca Scharf** · Independent educational analysis with AI assistance in data preparation, development, analysis and writing. No affiliation with Amtrak, NNEPRA or FRA. All reporting cutoffs are explicit. Source agencies retain their respective materials.
